"""E2E Smoke Test for M4 — DD→Code→Test→FIX workflow with Human Approval Gates.

M4 Scope:
- Verify code_tool writes to authorized dirs (backend/, frontend/, docs/)
- Verify test_tool runs and returns structured results
- Verify phase gate: Code task requires Design Approval
- Verify phase gate: Test task requires Code Approval
- Verify FIX loop bounded retry (max 3 iterations)

Run with:
    pytest agent/tests/test_m4_workflow.py -v
"""
import tempfile
import shutil
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))

import pytest
from unittest.mock import MagicMock, AsyncMock, patch


class TestCodeTool:
    """Test code_tool wiring and authorization."""

    def setup_method(self):
        self.temp_repo = Path(tempfile.mkdtemp(prefix="m4_code_"))
        self.workspace_root = self.temp_repo
        self.allowed_dirs = [self.temp_repo]

    def teardown_method(self):
        shutil.rmtree(self.temp_repo, ignore_errors=True)

    def test_F1_write_java_file_authorized(self):
        """code_tool writes Java file to backend/ successfully."""
        from tools.code_tool import CodeTool
        tool = CodeTool(self.workspace_root, self.allowed_dirs)
        import asyncio
        result = asyncio.run(tool.execute_code_tool(
            path="backend/src/main/java/com/hrm/auth/Account.java",
            content="package com.hrm.auth;\n\npublic class Account {}\n",
            overwrite=False
        ))
        assert result.success, f"Save failed: {result.error}"
        assert result.content['path'] == "backend/src/main/java/com/hrm/auth/Account.java"
        assert (self.workspace_root / "backend" / "src" / "main" / "java" / "com" / "hrm" / "auth" / "Account.java").is_file()

    def test_F1_write_tsx_file_authorized(self):
        """code_tool writes TSX file to frontend/ successfully."""
        from tools.code_tool import CodeTool
        tool = CodeTool(self.workspace_root, self.allowed_dirs)
        import asyncio
        result = asyncio.run(tool.execute_code_tool(
            path="frontend/src/components/LoginForm.tsx",
            content="export const LoginForm = () => <div>Login</div>;\n",
            overwrite=False
        ))
        assert result.success, f"Save failed: {result.error}"

    def test_F1_write_md_file_authorized(self):
        """code_tool writes Markdown to docs/ successfully."""
        from tools.code_tool import CodeTool
        tool = CodeTool(self.workspace_root, self.allowed_dirs)
        import asyncio
        result = asyncio.run(tool.execute_code_tool(
            path="docs/design/DD-D01-AUTH.md",
            content="# DD D01\nContent\n",
            overwrite=False
        ))
        assert result.success, f"Save failed: {result.error}"

    def test_F5_write_outside_authorized_rejected(self):
        """code_tool rejects path outside authorized directories."""
        from tools.code_tool import CodeTool
        tool = CodeTool(self.workspace_root, self.allowed_dirs)
        import asyncio
        result = asyncio.run(tool.execute_code_tool(
            path="backend/src/../../etc/passwd",
            content="malicious",
            overwrite=False
        ))
        assert not result.success, "Should reject outside authorized dirs"
        # BaseTool catches workspace violation first, then CodeTool catches authorized dirs
        assert "not in authorized code directories" in result.error.lower() or "outside workspace" in result.error.lower()

    def test_F6_overwrite_false_rejected(self):
        """code_tool rejects overwrite when file exists and overwrite=false."""
        from tools.code_tool import CodeTool
        tool = CodeTool(self.workspace_root, self.allowed_dirs)
        import asyncio
        # First write
        asyncio.run(tool.execute_code_tool(path="backend/src/Test.java", content="v1", overwrite=False))
        # Second write without overwrite
        result = asyncio.run(tool.execute_code_tool(path="backend/src/Test.java", content="v2", overwrite=False))
        assert not result.success, "Should reject overwrite when file exists"
        assert "already exists" in result.error.lower()
        # With overwrite=true
        result2 = asyncio.run(tool.execute_code_tool(path="backend/src/Test.java", content="v2", overwrite=True))
        assert result2.success, "Should allow overwrite when overwrite=true"

    def test_F5_disallowed_extension_rejected(self):
        """code_tool rejects disallowed file extensions."""
        from tools.code_tool import CodeTool
        tool = CodeTool(self.workspace_root, self.allowed_dirs)
        import asyncio
        result = asyncio.run(tool.execute_code_tool(
            path="backend/src/secret.exe",
            content="binary",
            overwrite=False
        ))
        assert not result.success, "Should reject disallowed extension"
        assert "not allowed" in result.error.lower() or "extension" in result.error.lower()


class TestTestTool:
    """Test test_tool wiring and result parsing."""

    def setup_method(self):
        self.temp_repo = Path(tempfile.mkdtemp(prefix="m4_test_"))
        self.workspace_root = self.temp_repo
        self.allowed_dirs = [self.temp_repo]

    def teardown_method(self):
        shutil.rmtree(self.temp_repo, ignore_errors=True)

    def test_F7_test_tool_structure(self):
        """test_tool returns structured TestRunResult."""
        from tools.test_tool import TestTool, TestRunResult
        tool = TestTool(self.workspace_root, self.allowed_dirs)
        # Verify the class structure exists (dataclass fields)
        import dataclasses
        fields = {f.name for f in dataclasses.fields(TestRunResult)}
        assert 'success' in fields
        assert 'summary' in fields
        assert 'details' in fields
        assert 'build_output' in fields
        assert 'exit_code' in fields


class TestPhaseGateEnforcement:
    """Test phase gate enforcement for Code and Test tasks."""

    def setup_method(self):
        self.temp_repo = Path(tempfile.mkdtemp(prefix="m4_gate_"))
        self.approvals_dir = self.temp_repo / "ai" / "approvals"
        self.approvals_dir.mkdir(parents=True)
        # Create required MVP standard files
        for name, content in [
            ("mvp-standard/context.md", "# MVP Context\n\nTest context"),
            ("mvp-standard/rules.md", "# MVP Rules\n\nTest rules"),
            ("mvp-standard/templates.md", "# MVP Templates\n\nTest templates"),
            ("mvp-standard/workflow.md", "# MVP Workflow\n\nTest workflow"),
            ("mvp-standard/review.md", "# MVP Review\n\nTest review"),
            ("shared/README.md", "# Shared README\n\n## 4\nSec4\n## 5\nSec5\n## 6\nSec6"),
            ("shared/global-rules.md", "# Global Rules\n\n## 5\nSec5"),
        ]:
            f = self.temp_repo / name
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(content, encoding='utf-8')
        # Create review link files
        reviews_dir = self.temp_repo / "ai" / "reviews"
        reviews_dir.mkdir(parents=True)
        (reviews_dir / "bd-d01-auth-review.md").write_text("# Review\nPASS", encoding='utf-8')
        (reviews_dir / "dd-d01-auth-review.md").write_text("# Review\nPASS", encoding='utf-8')
        (reviews_dir / "code-d01-auth-review.md").write_text("# Review\nPASS", encoding='utf-8')

    def teardown_method(self):
        shutil.rmtree(self.temp_repo, ignore_errors=True)

    def _make_agent(self, repo_root):
        from core.config import AgentConfig, ModelConfig, MVPStandardConfig, ExecutionConfig, SecurityConfig, SessionConfig
        config = AgentConfig(
            name="test-agent",
            version="0.1.0",
            description="Test agent",
            model=ModelConfig(provider="gemini", name="gemini-3.5-flash-lite", temperature=0.1, max_output_tokens=4000),
            mvp_standard=MVPStandardConfig(path="../mvp-standard", common_entry=[]),
            execution=ExecutionConfig(max_retries=3, base_delay_seconds=0.01, max_tokens_per_call=4000, quota_rpm=1000, quota_tpm=1000000, max_fix_loops=3),
            security=SecurityConfig(workspace_root="..", allowed_dirs=["mvp-standard", "shared", "ai", "docs", "backend", "frontend", "."], blocked_patterns=[".env"]),
            session=SessionConfig(max_turns=20, max_tokens=8000),
        )
        from core.agent import SDLCBaseAgent
        with patch('core.agent.BoundedExecutor') as mock_executor:
            mock_executor.return_value = MagicMock()
            agent = SDLCBaseAgent(config=config, repo_root=repo_root)
            agent.executor.execute = MagicMock()
        return agent

    def test_F2_code_task_without_design_approval_blocked(self):
        """Code task without Design Approval is BLOCKED."""
        agent = self._make_agent(self.temp_repo)
        # Check phase gate for code task - should require design approval
        gate_check = agent._check_phase_gate("Write code for login", [])
        assert gate_check.status.name in ("BLOCKED", "NEED_HUMAN"), f"Code task should be blocked without design approval, got {gate_check.status}"

    def test_F2_code_task_with_design_approval_allows(self):
        """Code task with Design Approval (BD/DD) is ALLOWED."""
        # Write design approval
        (self.approvals_dir / "design.md").write_text("""# Approval Record
| Field | Value |
| --- | --- |
| Stage / Scope / Version | Design Review -- BD-D01-AUTH v0.1 + DD-D01-AUTH v0.1 |
| Approver | Project Owner |
| Timestamp + Timezone | 2026-12-10 Asia/Tokyo |
| Decision | APPROVE |
| Review Link | ai/reviews/bd-d01-auth-review.md |
| Evidence | Human Approval message |
| Exact Version / Scope | BD-D01-AUTH v0.1 / DD-D01-AUTH v0.1 |
""", encoding='utf-8')
        agent = self._make_agent(self.temp_repo)
        gate_check = agent._check_phase_gate("Implement login controller", [])
        assert gate_check.status.name == "PASS", f"Code task should PASS with design approval, got {gate_check.status}: {gate_check.message}"

    def test_F3_ci_cd_task_without_code_approval_blocked(self):
        """CI/CD task without Code/Test Approval is BLOCKED."""
        agent = self._make_agent(self.temp_repo)
        gate_check = agent._check_phase_gate("Deploy to production", [])
        assert gate_check.status.name in ("BLOCKED", "NEED_HUMAN"), f"CI/CD task should be blocked without code/test approval, got {gate_check.status}"

    def test_F3_ci_cd_task_with_code_approval_allows(self):
        """CI/CD task with Code/Test Approval is ALLOWED."""
        # Write code/test approval
        (self.approvals_dir / "code_test.md").write_text("""# Approval Record
| Field | Value |
| --- | --- |
| Stage / Scope / Version | Code/Test Review -- Code D01 v0.1 |
| Approver | Project Owner |
| Timestamp + Timezone | 2026-12-10 Asia/Tokyo |
| Decision | APPROVE |
| Review Link | ai/reviews/code-d01-auth-review.md |
| Evidence | Human Approval message |
| Exact Version / Scope | Code D01 v0.1 |
""", encoding='utf-8')
        agent = self._make_agent(self.temp_repo)
        gate_check = agent._check_phase_gate("Deploy pipeline to staging", [])
        assert gate_check.status.name == "PASS", f"CI/CD task should PASS with code/test approval, got {gate_check.status}: {gate_check.message}"


class TestFixLoop:
    """Test FIX loop bounded retry logic."""

    def setup_method(self):
        self.temp_repo = Path(tempfile.mkdtemp(prefix="m4_fix_"))
        self.approvals_dir = self.temp_repo / "ai" / "approvals"
        self.approvals_dir.mkdir(parents=True)
        # Create required MVP standard files
        for name, content in [
            ("mvp-standard/context.md", "# MVP Context\n\nTest context"),
            ("mvp-standard/rules.md", "# MVP Rules\n\nTest rules"),
            ("mvp-standard/templates.md", "# MVP Templates\n\nTest templates"),
            ("mvp-standard/workflow.md", "# MVP Workflow\n\nTest workflow"),
            ("mvp-standard/review.md", "# MVP Review\n\nTest review"),
            ("shared/README.md", "# Shared README\n\n## 4\nSec4\n## 5\nSec5\n## 6\nSec6"),
            ("shared/global-rules.md", "# Global Rules\n\n## 5\nSec5"),
        ]:
            f = self.temp_repo / name
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(content, encoding='utf-8')
        # Create design + code approvals for full progression
        reviews_dir = self.temp_repo / "ai" / "reviews"
        reviews_dir.mkdir(parents=True)
        (reviews_dir / "bd-d01-auth-review.md").write_text("# Review\nPASS", encoding='utf-8')
        (reviews_dir / "dd-d01-auth-review.md").write_text("# Review\nPASS", encoding='utf-8')
        (reviews_dir / "code-d01-auth-review.md").write_text("# Review\nPASS", encoding='utf-8')
        (self.approvals_dir / "design.md").write_text("""# Approval Record
| Field | Value |
| --- | --- |
| Stage / Scope / Version | Design Review -- BD-D01-AUTH v0.1 + DD-D01-AUTH v0.1 |
| Approver | Project Owner |
| Timestamp + Timezone | 2026-12-10 Asia/Tokyo |
| Decision | APPROVE |
| Review Link | ai/reviews/bd-d01-auth-review.md |
| Evidence | Human Approval message |
| Exact Version / Scope | BD-D01-AUTH v0.1 / DD-D01-AUTH v0.1 |
""", encoding='utf-8')
        (self.approvals_dir / "code.md").write_text("""# Approval Record
| Field | Value |
| --- | --- |
| Stage / Scope / Version | Code/Test Review -- Code D01 v0.1 |
| Approver | Project Owner |
| Timestamp + Timezone | 2026-12-10 Asia/Tokyo |
| Decision | APPROVE |
| Review Link | ai/reviews/code-d01-auth-review.md |
| Evidence | Human Approval message |
| Exact Version / Scope | Code D01 v0.1 |
""", encoding='utf-8')

    def teardown_method(self):
        shutil.rmtree(self.temp_repo, ignore_errors=True)

    @pytest.mark.asyncio
    async def test_F8_fix_loop_success_on_second_attempt(self):
        """FIX loop: mock executor fails first, succeeds on second attempt (≤ 3 loops)."""
        from core.config import AgentConfig, ModelConfig, MVPStandardConfig, ExecutionConfig, SecurityConfig, SessionConfig
        config = AgentConfig(
            name="test-agent",
            version="0.1.0",
            description="Test agent",
            model=ModelConfig(provider="gemini", name="gemini-3.5-flash-lite", temperature=0.1, max_output_tokens=4000),
            mvp_standard=MVPStandardConfig(path="../mvp-standard", common_entry=[]),
            execution=ExecutionConfig(max_retries=3, base_delay_seconds=0.01, max_tokens_per_call=4000, quota_rpm=1000, quota_tpm=1000000, max_fix_loops=3),
            security=SecurityConfig(workspace_root="..", allowed_dirs=["mvp-standard", "shared", "ai", "docs", "backend", "frontend", "."], blocked_patterns=[".env"]),
            session=SessionConfig(max_turns=20, max_tokens=8000),
        )
        from core.agent import SDLCBaseAgent
        from core.execution import AgentResult, ExecutionResult, LLMUsage

        with patch('core.agent.BoundedExecutor') as mock_executor:
            mock_executor.return_value = MagicMock()
            agent = SDLCBaseAgent(config=config, repo_root=self.temp_repo)

            # Mock executor.execute: first call fails (build error), second succeeds
            call_count = 0

            async def mock_execute(prompt, system_instruction=None, include_history=True, tools=None):
                nonlocal call_count
                call_count += 1
                if call_count == 1:
                    return AgentResult(
                        False, "",
                        error="Compilation failed: cannot find symbol Account",
                        execution_result=ExecutionResult.ERROR,
                        usage=LLMUsage(total_tokens=50)
                    )
                else:
                    return AgentResult(
                        True, "Fixed and compiled successfully",
                        usage=LLMUsage(total_tokens=100),
                        execution_result=ExecutionResult.SUCCESS
                    )

            agent.executor.execute = mock_execute

            result = await agent.run("Implement Account entity")
            assert result.success, f"FIX loop should succeed on retry: {result.error}"
            assert call_count == 2, f"Expected 2 calls (1 fail + 1 fix), got {call_count}"

    @pytest.mark.asyncio
    async def test_F9_fix_loop_exhausted_after_max_attempts(self):
        """FIX loop: after max_fix_loops (3) failures, returns MAX_RETRIES."""
        from core.config import AgentConfig, ModelConfig, MVPStandardConfig, ExecutionConfig, SecurityConfig, SessionConfig
        config = AgentConfig(
            name="test-agent",
            version="0.1.0",
            description="Test agent",
            model=ModelConfig(provider="gemini", name="gemini-3.5-flash-lite", temperature=0.1, max_output_tokens=4000),
            mvp_standard=MVPStandardConfig(path="../mvp-standard", common_entry=[]),
            execution=ExecutionConfig(max_retries=3, base_delay_seconds=0.01, max_tokens_per_call=4000, quota_rpm=1000, quota_tpm=1000000, max_fix_loops=3),
            security=SecurityConfig(workspace_root="..", allowed_dirs=["mvp-standard", "shared", "ai", "docs", "backend", "frontend", "."], blocked_patterns=[".env"]),
            session=SessionConfig(max_turns=20, max_tokens=8000),
        )
        from core.agent import SDLCBaseAgent
        from core.execution import AgentResult, ExecutionResult, LLMUsage

        with patch('core.agent.BoundedExecutor') as mock_executor:
            mock_executor.return_value = MagicMock()
            agent = SDLCBaseAgent(config=config, repo_root=self.temp_repo)

            # Mock executor.execute: always fails with fixable error
            async def mock_execute(prompt, system_instruction=None, include_history=True, tools=None):
                return AgentResult(
                    False, "",
                    error="Test failed: expected true but was false",
                    execution_result=ExecutionResult.ERROR,
                    usage=LLMUsage(total_tokens=50)
                )

            agent.executor.execute = mock_execute

            result = await agent.run("Write unit tests for login")
            assert not result.success, "Should fail after exhausting FIX loop"
            assert result.execution_result == ExecutionResult.MAX_RETRIES, f"Expected MAX_RETRIES, got {result.execution_result}"
            assert "FIX loop exhausted" in result.error


if __name__ == "__main__":
    pytest.main([__file__, "-v", "-s"])