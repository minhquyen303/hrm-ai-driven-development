"""E2E Smoke Test for M5 — Login End-to-End MVP (Analysis→RD→BD→DD→Code→Test).

M5 Scope:
- Verify full phase gate progression for Login D01 workflow
- Verify all 4 gate types: analysis, requirement, design, code_test
- Verify save_document/code_tool write to correct phase directories
- Mock executor (no real LLM), temp workspace (no real repo changes)

Run with:
    pytest agent/tests/test_m5_workflow.py -v
"""
import tempfile
import shutil
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))

import pytest
from unittest.mock import MagicMock, AsyncMock, patch


class TestM5GateProgression:
    """Test full Login workflow phase gate progression."""

    def setup_method(self):
        self.temp_repo = Path(tempfile.mkdtemp(prefix="m5_login_"))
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
        for name in ["req-d01-auth-review.md", "qa-d01-auth-review.md",
                     "rd-d01-auth-review.md", "bd-d01-auth-review.md",
                     "dd-d01-auth-review.md", "code-d01-auth-review.md"]:
            (reviews_dir / name).write_text("# Review\nPASS", encoding='utf-8')

    def teardown_method(self):
        shutil.rmtree(self.temp_repo, ignore_errors=True)

    def _write_approval(self, filename: str, content: str):
        (self.approvals_dir / filename).write_text(content, encoding='utf-8')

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

    def _write_all_approvals(self):
        """Write all 4 approval types needed for full Login workflow."""
        # Analysis Approval (for RD gate)
        self._write_approval("analysis.md", """# Approval Record
| Field | Value |
| --- | --- |
| Stage / Scope / Version | Analysis/Q&A Human Approval -- REQ-D01-AUTH v0.1 + QA-D01-AUTH v0.1 |
| Approver | Project Owner |
| Timestamp + Timezone | 2026-12-10 Asia/Tokyo |
| Decision | APPROVE |
| Review Link | ai/reviews/req-d01-auth-review.md |
| Evidence | Human Approval message |
| Exact Version / Scope | REQ-D01-AUTH v0.1 / QA-D01-AUTH v0.1 |
""")
        # Requirement Approval (for BD/DD gate)
        self._write_approval("requirement.md", """# Approval Record
| Field | Value |
| --- | --- |
| Stage / Scope / Version | Requirement Approval -- RD-D01-AUTH v0.1 |
| Approver | Project Owner |
| Timestamp + Timezone | 2026-12-10 Asia/Tokyo |
| Decision | APPROVE |
| Review Link | ai/reviews/rd-d01-auth-review.md |
| Evidence | Human Approval message |
| Exact Version / Scope | RD-D01-AUTH v0.1 |
""")
        # Design Approval (for Code gate)
        self._write_approval("design.md", """# Approval Record
| Field | Value |
| --- | --- |
| Stage / Scope / Version | Design Review -- BD-D01-AUTH v0.1 + DD-D01-AUTH v0.1 |
| Approver | Project Owner |
| Timestamp + Timezone | 2026-12-10 Asia/Tokyo |
| Decision | APPROVE |
| Review Link | ai/reviews/bd-d01-auth-review.md |
| Evidence | Human Approval message |
| Exact Version / Scope | BD-D01-AUTH v0.1 / DD-D01-AUTH v0.1 |
""")
        # Code/Test Approval (for Test gate)
        self._write_approval("code_test.md", """# Approval Record
| Field | Value |
| --- | --- |
| Stage / Scope / Version | Code/Test Review -- Code D01 v0.1 |
| Approver | Project Owner |
| Timestamp + Timezone | 2026-12-10 Asia/Tokyo |
| Decision | APPROVE |
| Review Link | ai/reviews/code-d01-auth-review.md |
| Evidence | Human Approval message |
| Exact Version / Scope | Code D01 v0.1 |
""")

    def test_G1_gate_analysis_allows_rd(self):
        """Analysis Approval allows RD task."""
        self._write_approval("analysis.md", """# Approval Record
| Field | Value |
| --- | --- |
| Stage / Scope / Version | Analysis/Q&A Human Approval -- REQ-D01-AUTH v0.1 + QA-D01-AUTH v0.1 |
| Approver | Project Owner |
| Timestamp + Timezone | 2026-12-10 Asia/Tokyo |
| Decision | APPROVE |
| Review Link | ai/reviews/req-d01-auth-review.md |
| Evidence | Human Approval message |
| Exact Version / Scope | REQ-D01-AUTH v0.1 / QA-D01-AUTH v0.1 |
""")
        agent = self._make_agent(self.temp_repo)
        # RD task requires analysis approval
        gate_check = agent._check_phase_gate("Create requirement definition for login", [])
        assert gate_check.status.name == "PASS", f"RD should PASS with analysis approval: {gate_check.message}"

    def test_G2_gate_requirement_allows_bd(self):
        """Requirement Approval allows BD task."""
        self._write_approval("requirement.md", """# Approval Record
| Field | Value |
| --- | --- |
| Stage / Scope / Version | Requirement Approval -- RD-D01-AUTH v0.1 |
| Approver | Project Owner |
| Timestamp + Timezone | 2026-12-10 Asia/Tokyo |
| Decision | APPROVE |
| Review Link | ai/reviews/rd-d01-auth-review.md |
| Evidence | Human Approval message |
| Exact Version / Scope | RD-D01-AUTH v0.1 |
""")
        agent = self._make_agent(self.temp_repo)
        # BD task requires requirement approval
        gate_check = agent._check_phase_gate("Create basic design for login", [])
        assert gate_check.status.name == "PASS", f"BD should PASS with requirement approval: {gate_check.message}"

    def test_G3_gate_requirement_allows_dd(self):
        """Requirement Approval allows DD task (DD is in BD/DD phase)."""
        self._write_approval("requirement.md", """# Approval Record
| Field | Value |
| --- | --- |
| Stage / Scope / Version | Requirement Approval -- RD-D01-AUTH v0.1 |
| Approver | Project Owner |
| Timestamp + Timezone | 2026-12-10 Asia/Tokyo |
| Decision | APPROVE |
| Review Link | ai/reviews/rd-d01-auth-review.md |
| Evidence | Human Approval message |
| Exact Version / Scope | RD-D01-AUTH v0.1 |
""")
        agent = self._make_agent(self.temp_repo)
        # DD task is in BD/DD phase, requires Requirement Approval
        gate_check = agent._check_phase_gate("Create detailed design for login", [])
        assert gate_check.status.name == "PASS", f"DD should PASS with requirement approval: {gate_check.message}"

    def test_G4_gate_design_allows_code(self):
        """Design Approval allows Code task."""
        self._write_approval("design.md", """# Approval Record
| Field | Value |
| --- | --- |
| Stage / Scope / Version | Design Review -- BD-D01-AUTH v0.1 + DD-D01-AUTH v0.1 |
| Approver | Project Owner |
| Timestamp + Timezone | 2026-12-10 Asia/Tokyo |
| Decision | APPROVE |
| Review Link | ai/reviews/bd-d01-auth-review.md |
| Evidence | Human Approval message |
| Exact Version / Scope | BD-D01-AUTH v0.1 / DD-D01-AUTH v0.1 |
""")
        agent = self._make_agent(self.temp_repo)
        # Code task requires design approval
        gate_check = agent._check_phase_gate("Implement login controller", [])
        assert gate_check.status.name == "PASS", f"Code should PASS with design approval: {gate_check.message}"

    def test_G5_gate_code_test_allows_test(self):
        """Code/Test Approval allows Test task."""
        self._write_approval("code_test.md", """# Approval Record
| Field | Value |
| --- | --- |
| Stage / Scope / Version | Code/Test Review -- Code D01 v0.1 |
| Approver | Project Owner |
| Timestamp + Timezone | 2026-12-10 Asia/Tokyo |
| Decision | APPROVE |
| Review Link | ai/reviews/code-d01-auth-review.md |
| Evidence | Human Approval message |
| Exact Version / Scope | Code D01 v0.1 |
""")
        agent = self._make_agent(self.temp_repo)
        # CI/CD task requires code_test approval
        gate_check = agent._check_phase_gate("Run integration tests for login", [])
        assert gate_check.status.name == "PASS", f"Test should PASS with code_test approval: {gate_check.message}"

    def test_G6_code_without_design_approval_blocked(self):
        """Code task without Design Approval is BLOCKED."""
        agent = self._make_agent(self.temp_repo)
        gate_check = agent._check_phase_gate("Write code for login", [])
        assert gate_check.status.name in ("BLOCKED", "NEED_HUMAN"), f"Code without design approval should be blocked: {gate_check.status}"

    @pytest.mark.asyncio
    async def test_G7_full_workflow_mock_progression(self):
        """Full Login workflow: Analysis→RD→BD→DD→Code→Test with mock executor."""
        self._write_all_approvals()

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

            # Mock executor.execute to return success for all tasks
            async def mock_execute(prompt, system_instruction=None, include_history=True, tools=None):
                return AgentResult(True, "Mock result", usage=LLMUsage(total_tokens=50), execution_result=ExecutionResult.SUCCESS)

            agent.executor.execute = mock_execute

            # Phase 1: Analysis (no gate)
            result1 = await agent.run("Analyze Login requirements")
            assert result1.success, f"Analysis failed: {result1.error}"

            # Phase 2: RD (needs Analysis approval)
            result2 = await agent.run("Create requirement definition for login")
            assert result2.success, f"RD failed: {result2.error}"

            # Phase 3: BD (needs Requirement approval)
            result3 = await agent.run("Create basic design for login")
            assert result3.success, f"BD failed: {result3.error}"

            # Phase 4: DD (needs Design approval)
            result4 = await agent.run("Create detailed design for login")
            assert result4.success, f"DD failed: {result4.error}"

            # Phase 5: Code (needs Design approval)
            result5 = await agent.run("Implement login controller and service")
            assert result5.success, f"Code failed: {result5.error}"

            # Phase 6: Test (needs Code approval)
            result6 = await agent.run("Run unit tests for login")
            assert result6.success, f"Test failed: {result6.error}"


class TestM5DocumentTools:
    """Test save_document and code_tool write to correct phase directories."""

    def setup_method(self):
        self.temp_repo = Path(tempfile.mkdtemp(prefix="m5_docs_"))
        self.workspace_root = self.temp_repo
        self.allowed_dirs = [self.temp_repo]

    def teardown_method(self):
        shutil.rmtree(self.temp_repo, ignore_errors=True)

    def test_save_document_analysis_phase(self):
        """save_document writes to docs/analysis/."""
        from tools.save_document import SaveDocumentTool
        tool = SaveDocumentTool(self.workspace_root, self.allowed_dirs)
        import asyncio
        result = asyncio.run(tool.execute_save_document(
            path="docs/analysis/REQ-D01-AUTH.md",
            content="# REQ D01\nContent",
            overwrite=False
        ))
        assert result.success, f"Save failed: {result.error}"
        assert (self.workspace_root / "docs" / "analysis" / "REQ-D01-AUTH.md").is_file()

    def test_save_document_rd_phase(self):
        """save_document writes to docs/rd/."""
        from tools.save_document import SaveDocumentTool
        tool = SaveDocumentTool(self.workspace_root, self.allowed_dirs)
        import asyncio
        result = asyncio.run(tool.execute_save_document(
            path="docs/rd/RD-D01-AUTH.md",
            content="# RD D01\nContent",
            overwrite=False
        ))
        assert result.success, f"Save failed: {result.error}"

    def test_save_document_bd_phase(self):
        """save_document writes to docs/bd/."""
        from tools.save_document import SaveDocumentTool
        tool = SaveDocumentTool(self.workspace_root, self.allowed_dirs)
        import asyncio
        result = asyncio.run(tool.execute_save_document(
            path="docs/bd/BD-D01-AUTH.md",
            content="# BD D01\nContent",
            overwrite=False
        ))
        assert result.success, f"Save failed: {result.error}"

    def test_save_document_design_phase(self):
        """save_document writes to docs/design/."""
        from tools.save_document import SaveDocumentTool
        tool = SaveDocumentTool(self.workspace_root, self.allowed_dirs)
        import asyncio
        result = asyncio.run(tool.execute_save_document(
            path="docs/design/DD-D01-AUTH.md",
            content="# DD D01\nContent",
            overwrite=False
        ))
        assert result.success, f"Save failed: {result.error}"

    def test_code_tool_backend_phase(self):
        """code_tool writes to backend/ for Code phase."""
        from tools.code_tool import CodeTool
        tool = CodeTool(self.workspace_root, self.allowed_dirs)
        import asyncio
        result = asyncio.run(tool.execute_code_tool(
            path="backend/src/main/java/com/hrm/auth/AuthController.java",
            content="package com.hrm.auth;\n@RestController\npublic class AuthController {}\n",
            overwrite=False
        ))
        assert result.success, f"Save failed: {result.error}"
        assert (self.workspace_root / "backend" / "src" / "main" / "java" / "com" / "hrm" / "auth" / "AuthController.java").is_file()

    def test_code_tool_frontend_phase(self):
        """code_tool writes to frontend/ for Code phase."""
        from tools.code_tool import CodeTool
        tool = CodeTool(self.workspace_root, self.allowed_dirs)
        import asyncio
        result = asyncio.run(tool.execute_code_tool(
            path="frontend/src/pages/LoginPage.tsx",
            content="export const LoginPage = () => <div>Login</div>;\n",
            overwrite=False
        ))
        assert result.success, f"Save failed: {result.error}"
        assert (self.workspace_root / "frontend" / "src" / "pages" / "LoginPage.tsx").is_file()

    def test_code_tool_test_phase_backend(self):
        """code_tool writes test files to backend/src/test/."""
        from tools.code_tool import CodeTool
        tool = CodeTool(self.workspace_root, self.allowed_dirs)
        import asyncio
        result = asyncio.run(tool.execute_code_tool(
            path="backend/src/test/java/com/hrm/auth/AuthControllerTest.java",
            content="package com.hrm.auth;\nclass AuthControllerTest {}\n",
            overwrite=False
        ))
        assert result.success, f"Save failed: {result.error}"

    def test_code_tool_test_phase_frontend(self):
        """code_tool writes test files to frontend/src/test/."""
        from tools.code_tool import CodeTool
        tool = CodeTool(self.workspace_root, self.allowed_dirs)
        import asyncio
        result = asyncio.run(tool.execute_code_tool(
            path="frontend/src/test/LoginPage.test.tsx",
            content="import { render } from '@testing-library/react';\ntest('renders', () => {});\n",
            overwrite=False
        ))
        assert result.success, f"Save failed: {result.error}"


if __name__ == "__main__":
    pytest.main([__file__, "-v", "-s"])