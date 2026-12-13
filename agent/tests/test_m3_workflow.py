"""E2E Smoke Test for M3 — Analysis→RD→BD→DD workflow with Human Approval Contract.

M3 Scope:
- Verify _has_human_approval_evidence() reads real approval records (fail-closed)
- Verify save_document tool wired and writes to authorized dirs only
- Verify phase gate progression with mock executor (no real LLM)

Run with:
    pytest agent/tests/test_m3_workflow.py -v
"""
import tempfile
import shutil
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))

import pytest
from unittest.mock import MagicMock, AsyncMock, patch


class TestHumanApprovalContract:
    """Test _has_human_approval_evidence against PLAN-M3-DESIGN §3 contract."""

    def setup_method(self):
        self.temp_repo = Path(tempfile.mkdtemp(prefix="m3_test_"))
        self.approvals_dir = self.temp_repo / "ai" / "approvals"
        self.approvals_dir.mkdir(parents=True)
        # Create required MVP standard files for agent initialization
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
        # Create review link files needed by approval tests
        reviews_dir = self.temp_repo / "ai" / "reviews"
        reviews_dir.mkdir(parents=True)
        (reviews_dir / "req-d01-auth-review.md").write_text("# Review\nPASS", encoding='utf-8')
        (reviews_dir / "rd-d01-auth-review.md").write_text("# Review\nPASS", encoding='utf-8')
        (reviews_dir / "qa-d01-auth-review.md").write_text("# Review\nPASS", encoding='utf-8')
        (reviews_dir / "bd-d01-auth-review.md").write_text("# Review\nPASS", encoding='utf-8')
        (reviews_dir / "dd-d01-auth-review.md").write_text("# Review\nPASS", encoding='utf-8')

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
            execution=ExecutionConfig(max_retries=3, base_delay_seconds=0.01, max_tokens_per_call=4000, quota_rpm=1000, quota_tpm=1000000),
            security=SecurityConfig(workspace_root="..", allowed_dirs=["mvp-standard", "shared", "ai", "docs"], blocked_patterns=[".env"]),
            session=SessionConfig(max_turns=20, max_tokens=8000),
        )
        from core.agent import SDLCBaseAgent
        with patch('core.agent.BoundedExecutor') as mock_executor:
            mock_executor.return_value = MagicMock()
            agent = SDLCBaseAgent(config=config, repo_root=repo_root)
            agent.executor.execute = MagicMock()
        return agent

    def test_E1_valid_analysis_approval_allows_rd(self):
        """Valid analysis approval (REQ + Q&A) allows RD task."""
        self._write_approval("analysis-approval.md", """# Approval Record
| Field | Value |
| --- | --- |
| Stage / Scope / Version | Analysis/Q&A Human Approval — REQ-D01-AUTH v0.1 + QA-D01-AUTH v0.1 |
| Approver | Project Owner |
| Timestamp + Timezone | 2026-12-10 Asia/Tokyo |
| Decision | APPROVE |
| Review Link | ai/reviews/req-d01-auth-review.md |
| Evidence | Human Approval message in conversation |
| Exact Version / Scope | REQ-D01-AUTH v0.1 / QA-D01-AUTH v0.1 |
""")
        agent = self._make_agent(self.temp_repo)
        assert agent._has_human_approval_evidence('analysis') is True, "Analysis gate should PASS with valid approval"

    def test_E2_no_approval_blocks_bd(self):
        """No approval → BD task blocked (fail-closed)."""
        agent = self._make_agent(self.temp_repo)
        assert agent._has_human_approval_evidence('requirement') is False, "Requirement gate should BLOCK without approval"

    def test_E3_missing_field_rejected(self):
        """Approval missing a required field is rejected (fail-closed)."""
        self._write_approval("bad-approval.md", """# Approval Record
| Field | Value |
| --- | --- |
| Stage / Scope / Version | Requirement Approval — RD-D01-AUTH v0.1 |
| Approver | Project Owner |
| Timestamp + Timezone | 2026-12-10 Asia/Tokyo |
| Decision | APPROVE |
| Review Link | ai/reviews/rd-d01-auth-review.md |
| Evidence | Human Approval message in conversation |
| Exact Version / Scope |  # EMPTY - missing
""")
        agent = self._make_agent(self.temp_repo)
        assert agent._has_human_approval_evidence('requirement') is False, "Missing Exact Version/Scope should BLOCK"

    def test_E4_decision_not_approve_rejected(self):
        """Decision = Request Changes / Reject → rejected."""
        self._write_approval("reject-approval.md", """# Approval Record
| Field | Value |
| --- | --- |
| Stage / Scope / Version | Requirement Approval — RD-D01-AUTH v0.1 |
| Approver | Project Owner |
| Timestamp + Timezone | 2026-12-10 Asia/Tokyo |
| Decision | REQUEST CHANGES |
| Review Link | ai/reviews/rd-d01-auth-review.md |
| Evidence | Human Approval message |
| Exact Version / Scope | RD-D01-AUTH v0.1 |
""")
        agent = self._make_agent(self.temp_repo)
        assert agent._has_human_approval_evidence('requirement') is False, "REQUEST CHANGES should BLOCK"

    def test_E5_review_link_missing_file_rejected(self):
        """Review Link pointing to non-existent file → rejected."""
        self._write_approval("bad-link.md", """# Approval Record
| Field | Value |
| --- | --- |
| Stage / Scope / Version | Requirement Approval — RD-D01-AUTH v0.1 |
| Approver | Project Owner |
| Timestamp + Timezone | 2026-12-10 Asia/Tokyo |
| Decision | APPROVE |
| Review Link | ai/reviews/does-not-exist.md |
| Evidence | Human Approval message |
| Exact Version / Scope | RD-D01-AUTH v0.1 |
""")
        agent = self._make_agent(self.temp_repo)
        assert agent._has_human_approval_evidence('requirement') is False, "Missing review file should BLOCK"

    def test_E6_wrong_gate_scope_blocked(self):
        """Design approval cannot satisfy requirement gate (wrong scope mapping)."""
        self._write_approval("design-approval.md", """# Approval Record
| Field | Value |
| --- | --- |
| Stage / Scope / Version | Design Review — BD-D01-AUTH v0.1 + DD-D01-AUTH v0.1 |
| Approver | Project Owner |
| Timestamp + Timezone | 2026-12-10 Asia/Tokyo |
| Decision | APPROVE |
| Review Link | ai/reviews/bd-d01-auth-review.md |
| Evidence | Human Approval message |
| Exact Version / Scope | BD-D01-AUTH v0.1 / DD-D01-AUTH v0.1 |
""")
        agent = self._make_agent(self.temp_repo)
        assert agent._has_human_approval_evidence('requirement') is False, "Design approval should NOT satisfy requirement gate"
        assert agent._has_human_approval_evidence('design') is True, "Design approval SHOULD satisfy design gate"

    def test_E7_analysis_scope_requires_qna(self):
        """Analysis scope requires Q&A mention (not just Requirement)."""
        # Only Requirement mentioned, no Q&A → should NOT match analysis gate
        self._write_approval("req-only.md", """# Approval Record
| Field | Value |
| --- | --- |
| Stage / Scope / Version | Requirement Approval — REQ-D01-AUTH v0.1 |
| Approver | Project Owner |
| Timestamp + Timezone | 2026-12-10 Asia/Tokyo |
| Decision | APPROVE |
| Review Link | ai/reviews/req-d01-auth-review.md |
| Evidence | Human Approval message |
| Exact Version / Scope | REQ-D01-AUTH v0.1 |
""")
        agent = self._make_agent(self.temp_repo)
        assert agent._has_human_approval_evidence('analysis') is False, "Requirement-only approval should NOT satisfy analysis gate"


class TestSaveDocumentTool:
    """Test save_document tool wiring and authorization."""

    def setup_method(self):
        self.temp_repo = Path(tempfile.mkdtemp(prefix="m3_save_"))
        self.workspace_root = self.temp_repo
        # Allow entire workspace so BaseTool check passes; SaveDocumentTool's own AUTHORIZED_DIRS check will enforce doc dirs
        self.allowed_dirs = [self.temp_repo]

    def teardown_method(self):
        shutil.rmtree(self.temp_repo, ignore_errors=True)

    def test_E5_write_rd_doc_authorized(self):
        """save_document writes to docs/rd/ successfully."""
        from tools.save_document import SaveDocumentTool
        tool = SaveDocumentTool(self.workspace_root, self.allowed_dirs)
        import asyncio
        result = asyncio.run(tool.execute_save_document(
            path="docs/rd/RD-D01-AUTH.md",
            content="# RD D01\nContent",
            overwrite=False
        ))
        assert result.success, f"Save failed: {result.error}"
        assert result.content['path'] == "docs/rd/RD-D01-AUTH.md"
        assert (self.workspace_root / "docs" / "rd" / "RD-D01-AUTH.md").is_file()

    def test_E5_write_bd_doc_authorized(self):
        """save_document writes to docs/bd/ successfully."""
        from tools.save_document import SaveDocumentTool
        tool = SaveDocumentTool(self.workspace_root, self.allowed_dirs)
        import asyncio
        result = asyncio.run(tool.execute_save_document(
            path="docs/bd/BD-D01-AUTH.md",
            content="# BD D01\nContent",
            overwrite=False
        ))
        assert result.success, f"Save failed: {result.error}"

    def test_E5_write_design_doc_authorized(self):
        """save_document writes to docs/design/ successfully."""
        from tools.save_document import SaveDocumentTool
        tool = SaveDocumentTool(self.workspace_root, self.allowed_dirs)
        import asyncio
        result = asyncio.run(tool.execute_save_document(
            path="docs/design/DD-D01-AUTH.md",
            content="# DD D01\nContent",
            overwrite=False
        ))
        assert result.success, f"Save failed: {result.error}"

    def test_E5_write_outside_authorized_rejected(self):
        """save_document rejects path outside authorized directories."""
        from tools.save_document import SaveDocumentTool
        tool = SaveDocumentTool(self.workspace_root, self.allowed_dirs)
        import asyncio
        result = asyncio.run(tool.execute_save_document(
            path="backend/src/main/java/Secret.java",
            content="secret",
            overwrite=False
        ))
        assert not result.success, "Should reject outside authorized dirs"
        assert "not in authorized document directories" in result.error.lower()

    def test_E5_overwrite_false_rejected(self):
        """save_document rejects overwrite when file exists and overwrite=false."""
        from tools.save_document import SaveDocumentTool
        tool = SaveDocumentTool(self.workspace_root, self.allowed_dirs)
        import asyncio
        # First write
        asyncio.run(tool.execute_save_document(path="docs/rd/RD-D01-AUTH.md", content="v1", overwrite=False))
        # Second write without overwrite
        result = asyncio.run(tool.execute_save_document(path="docs/rd/RD-D01-AUTH.md", content="v2", overwrite=False))
        assert not result.success, "Should reject overwrite when file exists"
        assert "already exists" in result.error.lower()
        # With overwrite=true
        result2 = asyncio.run(tool.execute_save_document(path="docs/rd/RD-D01-AUTH.md", content="v2", overwrite=True))
        assert result2.success, "Should allow overwrite when overwrite=true"


class TestPhaseGateProgression:
    """Test Analysis→RD→BD progression with mock executor (E6)."""

    def setup_method(self):
        self.temp_repo = Path(tempfile.mkdtemp(prefix="m3_flow_"))
        self.approvals_dir = self.temp_repo / "ai" / "approvals"
        self.approvals_dir.mkdir(parents=True)
        # Write required MVP standard files
        for name, content in [
            ("mvp-standard/context.md", "# MVP Context\n\nTest context"),
            ("mvp-standard/rules.md", "# MVP Rules\n\nTest rules"),
            ("shared/README.md", "# Shared README\n\n## 4\nSec4\n## 5\nSec5\n## 6\nSec6"),
            ("shared/global-rules.md", "# Global Rules\n\n## 5\nSec5"),
        ]:
            f = self.temp_repo / name
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(content)
        # Write analysis + requirement approvals
        (self.approvals_dir / "analysis.md").write_text("""# Approval Record
| Field | Value |
| --- | --- |
| Stage / Scope / Version | Analysis/Q&A Human Approval -- REQ-D01-AUTH v0.1 + QA-D01-AUTH v0.1 |
| Approver | Project Owner |
| Timestamp + Timezone | 2026-12-10 Asia/Tokyo |
| Decision | APPROVE |
| Review Link | ai/reviews/req-d01-auth-review.md |
| Evidence | Human Approval message |
| Exact Version / Scope | REQ-D01-AUTH v0.1 / QA-D01-AUTH v0.1 |
""", encoding='utf-8')
        (self.approvals_dir / "requirement.md").write_text("""# Approval Record
| Field | Value |
| --- | --- |
| Stage / Scope / Version | Requirement Approval -- RD-D01-AUTH v0.1 |
| Approver | Project Owner |
| Timestamp + Timezone | 2026-12-10 Asia/Tokyo |
| Decision | APPROVE |
| Review Link | ai/reviews/rd-d01-auth-review.md |
| Evidence | Human Approval message |
| Exact Version / Scope | RD-D01-AUTH v0.1 |
""", encoding='utf-8')
        # Create review link files
        reviews_dir = self.temp_repo / "ai" / "reviews"
        reviews_dir.mkdir(parents=True)
        (reviews_dir / "req-d01-auth-review.md").write_text("# Review\nPASS", encoding='utf-8')
        (reviews_dir / "rd-d01-auth-review.md").write_text("# Review\nPASS", encoding='utf-8')

    def teardown_method(self):
        shutil.rmtree(self.temp_repo, ignore_errors=True)

    @pytest.mark.asyncio
    async def test_E6_analysis_then_rd_then_bd_progression(self):
        """Analysis (no gate) → RD (analysis approval) → BD (requirement approval) all PASS."""
        from core.config import AgentConfig, ModelConfig, MVPStandardConfig, ExecutionConfig, SecurityConfig, SessionConfig
        config = AgentConfig(
            name="test-agent",
            version="0.1.0",
            description="Test agent",
            model=ModelConfig(provider="gemini", name="gemini-3.5-flash-lite", temperature=0.1, max_output_tokens=4000),
            mvp_standard=MVPStandardConfig(path="../mvp-standard", common_entry=[]),
            execution=ExecutionConfig(max_retries=3, base_delay_seconds=0.01, max_tokens_per_call=4000, quota_rpm=1000, quota_tpm=1000000),
            security=SecurityConfig(workspace_root="..", allowed_dirs=["mvp-standard", "shared", "ai", "docs"], blocked_patterns=[".env"]),
            session=SessionConfig(max_turns=20, max_tokens=8000),
        )
        from core.agent import SDLCBaseAgent
        from core.execution import AgentResult, ExecutionResult, LLMUsage

        with patch('core.agent.BoundedExecutor') as mock_executor:
            mock_executor.return_value = MagicMock()
            agent = SDLCBaseAgent(config=config, repo_root=self.temp_repo)

            # Mock executor.execute to return success
            async def mock_execute(prompt, system_instruction=None, include_history=True, tools=None):
                return AgentResult(True, "Mock result", usage=LLMUsage(total_tokens=50), execution_result=ExecutionResult.SUCCESS)

            agent.executor.execute = mock_execute

            # Task 1: Analysis — no gate, should PASS
            result1 = await agent.run("Analyze login requirements")
            assert result1.success, f"Analysis failed: {result1.error}"

            # Task 2: RD — needs analysis approval (present)
            result2 = await agent.run("Create requirement definition for login")
            assert result2.success, f"RD failed: {result2.error}"

            # Task 3: BD — needs requirement approval (present)
            result3 = await agent.run("Create basic design for login")
            assert result3.success, f"BD failed: {result3.error}"


if __name__ == "__main__":
    pytest.main([__file__, "-v", "-s"])