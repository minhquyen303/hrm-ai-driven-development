"""SDLC Agent MVP - Main Agent Class."""
import asyncio
import re
import sys
from pathlib import Path
from typing import Optional

# Ensure agent package root is in path for imports
_agent_root = Path(__file__).parent.parent
if str(_agent_root) not in sys.path:
    sys.path.insert(0, str(_agent_root))

from core.config import load_config, get_gemini_api_key, AgentConfig
from core.session import SessionManager
from core.adk_agent import ADKBoundedExecutor as BoundedExecutor, AgentResult, ExecutionResult
from core.security import SecurityEnforcer
from routing.mvp_context import MVPContextLoader
from routing.mvp_rules import MVPRulesEnforcer, GateCheck, GateStatus
from routing.standard_loader import StandardLoader


class SDLCBaseAgent:
    """Single Agent with MVP Standard routing and execution control.

    M7.1: Added use_real_llm flag to enable real ADK/Gemini calls
    (default: False for test isolation; set True for demo/validation).
    """

    def __init__(self, config: Optional[AgentConfig] = None, repo_root: Optional[Path] = None, use_real_llm: bool = False):
        if config is None:
            config = load_config()
        if repo_root is None:
            repo_root = Path.cwd()

        self.config = config
        self.repo_root = repo_root.resolve()
        self.use_real_llm = use_real_llm

        # Initialize components
        self.session = SessionManager(
            max_turns=config.session.max_turns,
            max_tokens=config.session.max_tokens,
        )

        api_key = get_gemini_api_key()
        # Allow test mode without API key when use_real_llm=False
        test_mode = (api_key is None or api_key == "test-key") and not use_real_llm
        if test_mode:
            api_key = "test-key"  # Dummy key for testing

        # MVP context and rules need to be initialized first for system instruction
        self.mvp_context = MVPContextLoader(self.repo_root)
        self.mvp_rules = MVPRulesEnforcer(self.repo_root)
        self.standard_loader = StandardLoader(self.repo_root)

        # Load common entry on init
        self.mvp_context.load_common_entry()

        # Build system instruction after context is loaded
        system_instruction = self.mvp_context.get_system_prompt()

        # Build workspace root and allowed dirs for executor and security
        # workspace_root in config is relative to agent folder (where config.yaml lives)
        agent_folder = Path(__file__).resolve().parent.parent
        workspace_root = (agent_folder / config.security.workspace_root).resolve()
        allowed_dirs = [workspace_root / d for d in config.security.allowed_dirs]

        self.executor = BoundedExecutor(
            model_name=config.model.name,
            api_key=api_key,
            max_retries=config.execution.max_retries,
            base_delay_seconds=config.execution.base_delay_seconds,
            max_tokens_per_call=min(config.model.max_output_tokens, config.execution.max_tokens_per_call),
            temperature=config.model.temperature,
            quota_rpm=config.execution.quota_rpm,
            quota_tpm=config.execution.quota_tpm,
            agent_instruction=system_instruction,
            workspace_root=workspace_root,
            allowed_dirs=allowed_dirs,
        )

        self.security = SecurityEnforcer(
            workspace_root=workspace_root,
            allowed_dirs=allowed_dirs,
        )

        # Add system prompt to session (for local session tracking)
        system_prompt = self.mvp_context.get_system_prompt()
        self.session.add_system_message(system_prompt)

    async def run(self, task: str) -> AgentResult:
        """Run agent on a task with MVP Standard compliance and phase boundary enforcement.

        M2.4: Uses ADK persistent session for multi-turn conversation history.
        include_history=True enables conversation context via ADK session service.

        M4: Adds FIX loop for Code/Test tasks (bounded retry on build/test failures).
        """

        # 1. Verify scope
        scope_check = self.mvp_rules.check_scope(self.repo_root)
        if scope_check.status != scope_check.status.PASS:
            return AgentResult(
                success=False,
                content="",
                error=f"Scope check failed: {scope_check.message}",
                execution_result=ExecutionResult.ERROR,
            )

        # 2. Resolve task-relevant sections (lazy loading - only task-relevant)
        task_sections = self.mvp_context.resolve_task_scope(task)

        # 3. Check phase gate for task type - enforce Human Approval behavior
        phase_gate_check = self._check_phase_gate(task, task_sections)
        if phase_gate_check.status in (phase_gate_check.status.BLOCKED, phase_gate_check.status.NEED_HUMAN):
            return AgentResult(
                success=False,
                content="",
                error=f"Phase gate blocked: {phase_gate_check.message}",
                execution_result=ExecutionResult.ERROR,
            )

        # 4. Build prompt with context
        prompt = self._build_prompt(task, task_sections)

        # 5. Check for guessing
        guess_check = self.mvp_rules.check_no_guessing(prompt)
        if guess_check.status == guess_check.status.NEED_HUMAN:
            return AgentResult(
                success=False,
                content="",
                error=f"Guessing check failed: {guess_check.message}",
                execution_result=ExecutionResult.ERROR,
            )

        # 6. Execute with bounded LLM calls (multi-turn history + tools enabled)
        # M2.5: Enable all 4 custom tools; M3: add save_document; M4: add code_tool, test_tool; M6: add ci_cd_tool
        available_tools = ['list_files', 'read_file', 'search_files', 'load_standard', 'save_document', 'code_tool', 'test_tool', 'ci_cd_tool']

        # Determine if this is a Code/Test task that should use FIX loop
        is_code_test_task = self._is_code_or_test_task(task)

        if is_code_test_task:
            result = await self._run_with_fix_loop(task, prompt, available_tools)
        else:
            result = await self.executor.execute(
                prompt=prompt,
                system_instruction=None,
                include_history=True,
                tools=available_tools,
            )

        # 7. Add to local session history (for summary/caching)
        self.session.add_turn("user", task)
        if result.success:
            self.session.add_turn("assistant", result.content)
        else:
            self.session.add_turn("assistant", f"[ERROR] {result.error}")

        # 8. Sanitize output (executor already sanitizes, but defense in depth)
        if result.success:
            result.content = self.security.sanitize_output(result.content)

        return result

    def _is_code_or_test_task(self, task: str) -> bool:
        """Check if task is a Code or Test type that should use FIX loop."""
        import re
        task_lower = task.lower()
        code_keywords = ['code', 'implement', 'develop', 'write code', 'test case', 'test cases', 'unit test', 'unit tests']
        test_keywords = ['test', 'run test', 'execute test']
        return any(re.search(r'\b' + re.escape(kw) + r'\b', task_lower) for kw in code_keywords + test_keywords)

    async def _run_with_fix_loop(self, task: str, prompt: str, available_tools: list[str]) -> AgentResult:
        """Run Code/Test task with bounded FIX loop on failures.

        M4: Bounded retry loop (max_fix_loops) for build/test/lint failures.
        """
        max_fix_loops = self.config.execution.max_fix_loops
        current_prompt = prompt
        last_result = None

        for attempt in range(max_fix_loops + 1):  # +1 for initial attempt
            result = await self.executor.execute(
                prompt=current_prompt,
                system_instruction=None,
                include_history=True,
                tools=available_tools,
            )
            last_result = result

            # If success, return immediately
            if result.success:
                return result

            # If not a Code/Test task error (e.g., quota, scope), don't enter FIX loop
            if result.execution_result in (ExecutionResult.QUOTA_EXCEEDED, ExecutionResult.ERROR):
                # Check if error is fixable (build/test/lint failure)
                if not self._is_fixable_error(result.error or result.content):
                    return result

            # Prepare fix prompt for next iteration
            if attempt < max_fix_loops:
                fix_prompt = self._build_fix_prompt(task, result, attempt + 1)
                current_prompt = fix_prompt
                # Continue loop to retry with fix

        # Exhausted all fix attempts
        return AgentResult(
            success=False,
            content=last_result.content if last_result else "",
            error=f"FIX loop exhausted after {max_fix_loops} attempts. Last error: {last_result.error if last_result else 'unknown'}",
            execution_result=ExecutionResult.MAX_RETRIES,
            usage=last_result.usage if last_result else None,
            retries=max_fix_loops,
        )

    def _is_fixable_error(self, error_text: str) -> bool:
        """Check if error is a build/test/lint failure that FIX loop can address."""
        if not error_text:
            return False
        error_lower = error_text.lower()
        fixable_patterns = [
            'compilation failed', 'compile error', 'build failed',
            'test failed', 'test failure', 'tests failed',
            'lint error', 'lint failed', 'style error',
            'cannot find symbol', 'unresolved reference',
            'import error', 'missing import',
            'syntax error', 'type mismatch',
            'assertion failed', 'expected.*but was',
        ]
        return any(re.search(pattern, error_lower) for pattern in fixable_patterns)

    def _build_fix_prompt(self, original_task: str, failed_result: AgentResult, attempt: int) -> str:
        """Build prompt for FIX loop iteration."""
        error_info = failed_result.error or failed_result.content or "Unknown error"
        return f"""TASK: {original_task} (FIX attempt {attempt})

PREVIOUS ATTEMPT FAILED:
{error_info}

INSTRUCTIONS:
- Analyze the error above
- Use code_tool to fix the source code
- Use test_tool to verify the fix
- Do not change the overall approach unless the error indicates a fundamental design issue
- Follow MVP Standard rules strictly
- No guessing; source all claims to approved documents
"""

    def reset_session(self) -> None:
        """Reset both local session and ADK executor session for new conversation."""
        self.session.clear()
        # Re-add system prompt after clear
        system_prompt = self.mvp_context.get_system_prompt()
        self.session.add_system_message(system_prompt)
        # Reset ADK executor session (creates new session on next execute)
        self.executor.reset_session()

    def _check_phase_gate(self, task: str, task_sections: list[str]) -> GateCheck:
        """Check if task requires a phase gate with Human Approval.

        Per MVP Rules Item 3 and Workflow: Human Approval required at each gate.
        AI PASS/self-check/CI green never grants Human Approval.

        Returns:
            GateCheck with BLOCKED/NEED_HUMAN if gate not satisfied, PASS if OK
        """
        import re
        task_lower = task.lower()
        # Use word boundaries to avoid substring matches (e.g., "standard" matching "rd")
        words = set(re.findall(r'\b\w+\b', task_lower))

        def has_keyword(keywords):
            return any(re.search(r'\b' + re.escape(kw) + r'\b', task_lower) for kw in keywords)

        # Phase gate: Analysis/RD → Requirement Approval (Human) → BD/DD
        if has_keyword(['bd', 'basic design', 'business design', 'dd', 'detailed design']):
            has_req_approval = self._has_human_approval_evidence('requirement')
            return self.mvp_rules.check_approval_gate("BD/DD (requires Requirement Approval)", has_req_approval)

        # Phase gate: BD/DD → Design Review PASS + Human Approval → Code/Test
        if has_keyword(['code', 'implement', 'develop', 'write code', 'test case', 'test cases', 'unit test', 'unit tests']):
            has_design_approval = self._has_human_approval_evidence('design')
            return self.mvp_rules.check_approval_gate("Code/Test (requires Design Review + Human Approval)", has_design_approval)

        # Phase gate: Code/Test → Code/Test Review PASS + Human Approval → CI/CD
        if has_keyword(['ci', 'cd', 'deploy', 'pipeline', 'release', 'ci/cd']):
            has_code_approval = self._has_human_approval_evidence('code_test')
            return self.mvp_rules.check_approval_gate("CI/CD (requires Code/Test Review + Human Approval)", has_code_approval)

        # For RD tasks - require Requirement Approval before RD finalization
        # Use word boundary check for 'rd' to avoid matching 'standard', 'board', etc.
        if 'rd' in words or has_keyword(['requirement definition', 'use case', 'requirement doc']):
            has_analysis_approval = self._has_human_approval_evidence('analysis')
            return self.mvp_rules.check_approval_gate("RD (requires Analysis/Q&A Human Approval)", has_analysis_approval)

        # Default: no specific gate blocking
        from routing.mvp_rules import GateCheck, GateStatus
        return GateCheck("phase_gate", GateStatus.PASS, "No phase gate blocking for this task type")

    def _has_human_approval_evidence(self, gate_type: str) -> bool:
        """Check for Human Approval evidence for a gate type.

        M3 (PLAN-M3-DESIGN §3/§4.1): read-only verification of approval
        records in ``ai/approvals/`` against the Human Approval Contract.
        A record counts only when ALL of the following hold (fail-closed):
        - All 7 fields present and not ``Pending``: Stage/Scope/Version,
          Approver, Timestamp + Timezone, Decision, Review Link, Evidence,
          Exact Version/Scope.
        - Decision is an explicit APPROVE.
        - Timestamp contains a real date and a timezone token.
        - Review Link points to a file that exists in the repo.
        - Stage/Scope matches the keyword mapping for ``gate_type``.

        Approval is never inferred from silence, CI, an AI review PASS or
        a self-check (MVP Rules Item 3). Read-only: this never creates or
        modifies approval records.
        """
        import re

        approvals_dir = self.repo_root / "ai" / "approvals"
        if not approvals_dir.is_dir():
            return False

        def field_value(fields: dict, *names: str):
            for name in names:
                if name in fields:
                    return fields[name]
            return None

        def is_filled(value) -> bool:
            return bool(value) and value.strip().lower() not in ("", "pending", "n/a", "none")

        def scope_matches(scope_text: str) -> bool:
            s = scope_text.lower()
            if gate_type == 'analysis':
                return ('analysis' in s
                        or ('requirement' in s and ('q&a' in s or re.search(r'\bqa\b', s))))
            if gate_type == 'requirement':
                return ('requirement approval' in s
                        or bool(re.search(r'\brd\b', s)))
            if gate_type == 'design':
                return ('design' in s
                        or bool(re.search(r'\b(bd|dd)\b', s)))
            if gate_type == 'code_test':
                return ('code/test' in s or 'code_test' in s
                        or ('code' in s and 'test' in s))
            return False

        for path in sorted(approvals_dir.glob("*.md")):
            try:
                text = path.read_text(encoding='utf-8', errors='replace')
            except OSError:
                continue

            # Parse simple markdown table rows: | Field | Value |
            fields: dict[str, str] = {}
            for m in re.finditer(r'^\|\s*\**([^|*]+?)\**\s*\|\s*([^|]*?)\s*\|', text, re.MULTILINE):
                key = m.group(1).strip().lower()
                fields.setdefault(key, m.group(2).strip())

            stage_scope = field_value(fields, 'stage / scope / version', 'stage/scope/version',
                                      'stage / scope', 'scope')
            approver = field_value(fields, 'approver')
            timestamp = field_value(fields, 'timestamp + timezone', 'timestamp')
            decision = field_value(fields, 'decision')
            review_link = field_value(fields, 'review link', 'review')
            evidence = field_value(fields, 'evidence')
            exact_scope = field_value(fields, 'exact version / scope', 'exact version/scope',
                                      'exact version', 'version / scope')

            required = [stage_scope, approver, timestamp, decision, review_link, evidence, exact_scope]
            if not all(is_filled(v) for v in required):
                continue

            # Explicit APPROVE decision (not Request Changes / Reject / Pending)
            if not re.search(r'\bAPPROVE\b', decision, re.IGNORECASE):
                continue
            if re.search(r'\b(request changes|reject)', decision, re.IGNORECASE):
                continue

            # Real date + timezone token
            if not re.search(r'\d{4}-\d{2}-\d{2}', timestamp):
                continue
            if not re.search(r'\b(asia/tokyo|utc|gmt|[+-]\d{2}:?\d{2})\b', timestamp, re.IGNORECASE):
                continue

            # Review link must resolve to an existing file in the repo
            link = review_link.strip().strip('*`').strip()
            link_path = (self.repo_root / link)
            if not link_path.is_file():
                # Tolerate trailing text after the path token
                token = link.split()[0].strip('*`,;') if link.split() else ''
                if not token or not (self.repo_root / token).is_file():
                    continue

            # Scope must match the requested gate
            if not scope_matches(f"{stage_scope} {exact_scope}"):
                continue

            return True

        return False

    def _build_prompt(self, task: str, task_sections: list[str]) -> str:
        """Build prompt with task and relevant context."""
        parts = [
            f"TASK: {task}",
            "",
        ]

        if task_sections:
            parts.append("RELEVANT STANDARDS:")
            for sec_id in task_sections:
                try:
                    content = self.standard_loader.load(sec_id)
                    parts.append(f"\n--- {sec_id} ---")
                    parts.append(content[:5000])
                except FileNotFoundError:
                    parts.append(f"\n--- {sec_id} --- [NOT FOUND]")

        parts.extend([
            "",
            "INSTRUCTIONS:",
            "- Follow MVP Standard rules strictly",
            "- No guessing; source all claims to approved documents",
            "- Cite standard IDs and sections for any assertions",
            "- If information is missing, identify what Q&A is needed",
            "- Do not execute Git actions without explicit authorization",
        ])

        return "\n".join(parts)

    def get_quota_status(self) -> dict:
        """Get current quota status."""
        return self.executor.get_quota_status()

    def get_session_summary(self) -> dict:
        """Get session summary including ADK session info."""
        adk_session_id = self.executor.get_session_id()
        return {
            'turns': len([m for m in self.session.history if m.role != 'system']),
            'loaded_standards': list(self.session.loaded_standards.keys()),
            'quota': self.get_quota_status(),
            'adk_session_id': adk_session_id,
            'adk_session_active': adk_session_id is not None,
        }

    async def get_adk_session_history(self) -> list:
        """Get ADK session conversation history (for inspection/debugging)."""
        return await self.executor.get_session_history()


async def main():
    """Main entry point for testing."""
    import sys

    if len(sys.argv) < 2:
        print("Usage: python -m agent.core.agent <task>")
        sys.exit(1)

    task = " ".join(sys.argv[1:])

    try:
        agent = SDLCBaseAgent()
        print(f"Starting agent with model: {agent.config.model.name}")
        print(f"Task: {task}")
        print("-" * 50)

        result = await agent.run(task)

        print(f"Success: {result.success}")
        print(f"Execution: {result.execution_result.value}")
        print(f"Retries: {result.retries}")
        print(f"Usage: {result.usage.total_tokens} tokens")
        print("-" * 50)
        print(result.content if result.success else f"ERROR: {result.error}")

        print("-" * 50)
        print(f"Quota: {agent.get_quota_status()}")

    except Exception as e:
        print(f"FATAL: {e}")
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())