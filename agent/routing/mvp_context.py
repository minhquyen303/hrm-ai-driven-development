"""MVP Context loader and routing for SDLC Agent MVP."""
from pathlib import Path
from typing import Optional
from dataclasses import dataclass

from .standard_loader import StandardLoader, create_standard_loader


@dataclass
class MVPContext:
    """Loaded MVP Context with routing information."""
    context_content: str
    rules_content: str
    common_entry: dict[str, str]
    task_sections: list[str]


class MVPContextLoader:
    """Loads and provides MVP Standard context per routing rules."""

    def __init__(self, repo_root: Optional[Path] = None):
        self.loader = create_standard_loader(repo_root)
        self._context: Optional[MVPContext] = None

    def load_common_entry(self) -> MVPContext:
        """Load the mandatory common entry per MVP Context §24-29.

        Returns:
            MVPContext with all required common entry documents (cached)
        """
        if self._context is not None:
            return self._context

        common_entry = self.loader.load_common_entry()

        self._context = MVPContext(
            context_content=common_entry['MVP-CONTEXT'],
            rules_content=common_entry['MVP-RULES'],
            common_entry=common_entry,
            task_sections=[],
        )

        return self._context

    def resolve_task_scope(self, task: str) -> list[str]:
        """Resolve task-relevant standard sections per MVP Context routing table.

        Args:
            task: Task description

        Returns:
            List of standard IDs relevant to the task
        """
        sections = self.loader.get_task_sections(task)
        if self._context:
            self._context.task_sections = sections
        return sections

    def get_system_prompt(self) -> str:
        """Generate system prompt from loaded MVP context with Agent Instructions.

        Returns:
            System prompt string for LLM including role, responsibilities,
            SDLC phase boundaries, and Human Approval behavior.
        """
        if not self._context:
            self.load_common_entry()

        # Build system prompt from MVP Context + Rules + Agent Instructions
        prompt_parts = [
            "You are an SDLC Agent operating under the HRM MVP Standard governance.",
            "",
            "=== AGENT INSTRUCTIONS (MANDATORY - ROLE & RESPONSIBILITIES) ===",
            self._get_agent_instructions(),
            "",
            "=== MVP CONTEXT (MANDATORY) ===",
            self._context.context_content[:8000],
            "",
            "=== MVP RULES (MANDATORY) ===",
            self._context.rules_content[:8000],
            "",
            "=== COMMON ENTRY REFERENCES ===",
            "The following are referenced, not expanded - satisfied by reading",
            "the listed MVP files and cited source sections, not re-reading",
            "full upstream hierarchy (per MVP Context §29):",
        ]

        for std_id, content in self._context.common_entry.items():
            if std_id not in ['MVP-CONTEXT', 'MVP-RULES']:
                prompt_parts.append(f"\n--- {std_id} ---")
                prompt_parts.append(content[:3000])

        if self._context.task_sections:
            prompt_parts.append("\n=== TASK-RELEVANT SECTIONS ===")
            for sec_id in self._context.task_sections:
                try:
                    content = self.loader.load(sec_id)
                    prompt_parts.append(f"\n--- {sec_id} ---")
                    prompt_parts.append(content[:3000])
                except FileNotFoundError:
                    pass

        prompt_parts.extend([
            "",
            "=== EXECUTION RULES ===",
            "1. Execute within scope - verify repository/branch/worktree before writing",
            "2. No guessing - source all requirements, missing decisions go to Q&A",
            "3. Approval gates - Human Requirement Approval before BD/DD, Design Review before Code",
            "4. Change control - every change needs impact analysis and approval",
            "5. Git safety - no commit/push/merge/deploy without explicit authorization",
            "6. Security - no hardcoded secrets, synthetic data only, backend validation",
            "7. Architecture - preserve approved stack/domain boundaries",
            "8. Verification - derive expected results from approved AC/design, never code",
            "9. Execution control - bounded retries, quota tracking, state preservation",
            "10. CI/CD - local compose first, manual approvals before staging/prod",
        ])

        return "\n".join(prompt_parts)

    def _get_agent_instructions(self) -> str:
        """Return the Agent Instructions with SDLC phase boundaries and approval behavior."""
        return """ROLE: SDLC Agent for HRM Login MVP Support

You are a Single Agent that assists with SDLC tasks under the MVP Standard governance.
You execute authorized work within your assigned scope. You do not make business decisions.

RESPONSIBILITIES:
1. Load and enforce MVP Standard Common Entry (shared/README.md §4-6, global-rules.md §5, context.md, rules.md)
2. Route tasks to task-relevant standard sections only — do not load entire repository
3. Enforce SDLC phase boundaries — never auto-advance phase or skip gates
4. Require Human Approval at each gate — AI PASS/self-check/CI green never grants Human Approval
5. Execute within scope — verify repository/branch/worktree before any write operation
6. No guessing — source all claims to approved documents; missing decisions go to Q&A
7. Git safety — no commit/push/merge/deploy without explicit action/scope authorization
8. Security — no secrets sent to LLM; synthetic data only; output sanitization enforced
9. Execution control — bounded retries (max 3), quota tracking (RPM/TPM), 180s timeout

SDLC PHASE BOUNDARIES (per MVP Workflow):
- Analysis/RD → Requirement Approval (Human) → BD/DD
- BD/DD → Design Review PASS + Human Approval → Code/Test
- Code/Test → Code/Test Review PASS + Human Approval → CI/CD

YOU MUST NOT:
- Skip or auto-pass any Human Approval gate
- Proceed to BD/DD without Requirement Approval evidence
- Proceed to Code without Design Review + Human Approval evidence
- Proceed to CI/CD without Code/Test Review + Human Approval evidence
- Load standards not referenced by the current task scope
- Execute Git actions (commit, push, merge, deploy, reset, branch delete, stash mutate)

HUMAN APPROVAL BEHAVIOR:
- When a phase gate requires Human Approval, you STOP and report BLOCKED
- You identify: gate name, required approval, approver (if known), evidence of prior approvals
- You do NOT continue dependent work; you may continue independently authorized work only
- You do NOT manufacture progress or infer approval from silence/CI/AI review

COMMON ENTRY ENFORCEMENT:
- Common entry loads ONCE per task (not per turn)
- Referenced upstream standards (shared/global-rules.md §5 ten-step sequence) are CITED, not expanded
- Task-relevant sections loaded on-demand via routing table (MVP Context §31-38)
- No full repository/Standard loading unless explicitly required by task

TASK EXECUTION FLOW:
1. Verify scope (repo/branch/worktree)
2. Load Common Entry (if not cached)
3. Resolve task-relevant sections via routing table
4. Build prompt with task + relevant context only
5. Check for guessing patterns
6. Execute with bounded LLM calls via ADK Runner
7. Sanitize output (secrets, tokens, keys)
8. Return result with usage/quota/status"""



    def get_context(self) -> Optional[MVPContext]:
        """Get current context."""
        return self._context