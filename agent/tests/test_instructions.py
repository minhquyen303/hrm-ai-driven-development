"""Offline tests for M2.3 - Agent Instructions, Routing, and Approval Behavior.

Run with:
    pytest agent/tests/test_instructions.py -v
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

import pytest
from unittest.mock import MagicMock, patch


class TestAgentInstructions:
    """Test Agent Instructions are included in system prompt."""

    def test_system_prompt_contains_role(self, agent_config, temp_repo_root):
        """Test system prompt includes agent role."""
        from routing.mvp_context import MVPContextLoader

        loader = MVPContextLoader(temp_repo_root)
        loader.load_common_entry()
        prompt = loader.get_system_prompt()

        assert "ROLE: SDLC Agent for HRM Login MVP Support" in prompt
        assert "RESPONSIBILITIES:" in prompt
        assert "SDLC PHASE BOUNDARIES" in prompt
        assert "HUMAN APPROVAL BEHAVIOR" in prompt

    def test_system_prompt_contains_phase_boundaries(self, agent_config, temp_repo_root):
        """Test system prompt includes SDLC phase boundaries."""
        from routing.mvp_context import MVPContextLoader

        loader = MVPContextLoader(temp_repo_root)
        loader.load_common_entry()
        prompt = loader.get_system_prompt()

        # Check phase boundary rules
        assert "Analysis/RD" in prompt
        assert "Requirement Approval (Human)" in prompt
        assert "BD/DD" in prompt
        assert "Design Review PASS + Human Approval" in prompt
        assert "Code/Test" in prompt
        assert "Code/Test Review PASS + Human Approval" in prompt
        assert "CI/CD" in prompt

    def test_system_prompt_forbids_auto_advance(self, agent_config, temp_repo_root):
        """Test system prompt forbids auto-advancing phase or skipping gates."""
        from routing.mvp_context import MVPContextLoader

        loader = MVPContextLoader(temp_repo_root)
        loader.load_common_entry()
        prompt = loader.get_system_prompt()

        assert "YOU MUST NOT:" in prompt
        assert "Skip or auto-pass any Human Approval gate" in prompt
        assert "Proceed to BD/DD without Requirement Approval" in prompt
        assert "Proceed to Code without Design Review" in prompt
        assert "Proceed to CI/CD without Code/Test Review" in prompt

    def test_system_prompt_human_approval_behavior(self, agent_config, temp_repo_root):
        """Test system prompt includes Human Approval behavior."""
        from routing.mvp_context import MVPContextLoader

        loader = MVPContextLoader(temp_repo_root)
        loader.load_common_entry()
        prompt = loader.get_system_prompt()

        assert "HUMAN APPROVAL BEHAVIOR:" in prompt
        assert "you STOP and report BLOCKED" in prompt
        assert "do NOT continue dependent work" in prompt
        assert "do NOT manufacture progress" in prompt

    def test_system_prompt_common_entry_enforcement(self, agent_config, temp_repo_root):
        """Test system prompt enforces common entry loading once."""
        from routing.mvp_context import MVPContextLoader

        loader = MVPContextLoader(temp_repo_root)
        loader.load_common_entry()
        prompt = loader.get_system_prompt()

        assert "COMMON ENTRY ENFORCEMENT:" in prompt
        assert "Common entry loads ONCE per task" in prompt
        assert "Referenced upstream standards" in prompt
        assert "CITED, not expanded" in prompt


class TestTaskRouting:
    """Test task-based context routing."""

    def test_analysis_task_routes_to_analysis_standards(self, temp_repo_root):
        """Test analysis tasks route to Analysis Standard."""
        from routing.standard_loader import StandardLoader

        loader = StandardLoader(temp_repo_root)
        sections = loader.get_task_sections("Analyze login requirements")
        assert "ANALYSIS-STD" in sections
        assert "ANALYSIS-TEMPLATES" in sections

    def test_qa_task_routes_to_analysis_standards(self, temp_repo_root):
        """Test Q&A tasks route to Analysis Standard."""
        from routing.standard_loader import StandardLoader

        loader = StandardLoader(temp_repo_root)
        sections = loader.get_task_sections("Answer Q&A for login")
        assert "ANALYSIS-STD" in sections

    def test_rd_task_routes_to_rd_standards(self, temp_repo_root):
        """Test RD tasks route to RD Standard."""
        from routing.standard_loader import StandardLoader

        loader = StandardLoader(temp_repo_root)
        sections = loader.get_task_sections("Create RD for login use case")
        assert "RD-STD" in sections
        assert "RD-TEMPLATES" in sections

    def test_bd_task_routes_to_shared_tech(self, temp_repo_root):
        """Test BD tasks route to Shared Technical Standard."""
        from routing.standard_loader import StandardLoader

        loader = StandardLoader(temp_repo_root)
        sections = loader.get_task_sections("Create basic design for login")
        assert "SHARED-TECH" in sections

    def test_dd_task_routes_to_shared_tech(self, temp_repo_root):
        """Test DD tasks route to Shared Technical Standard."""
        from routing.standard_loader import StandardLoader

        loader = StandardLoader(temp_repo_root)
        sections = loader.get_task_sections("Create detailed design OpenAPI schema")
        assert "SHARED-TECH" in sections

    def test_code_task_routes_to_shared_tech(self, temp_repo_root):
        """Test code tasks route to Shared Technical Standard."""
        from routing.standard_loader import StandardLoader

        loader = StandardLoader(temp_repo_root)
        sections = loader.get_task_sections("Implement login endpoint")
        assert "SHARED-TECH" in sections

    def test_review_task_routes_to_review_standards(self, temp_repo_root):
        """Test review/CI/CD tasks route to review standards."""
        from routing.standard_loader import StandardLoader

        loader = StandardLoader(temp_repo_root)
        sections = loader.get_task_sections("Run CI/CD pipeline review")
        assert "MVP-REVIEW" in sections
        assert "SHARED-REVIEW-STD" in sections

    def test_routing_deduplicates(self, temp_repo_root):
        """Test routing deduplicates sections."""
        from routing.standard_loader import StandardLoader

        loader = StandardLoader(temp_repo_root)
        sections = loader.get_task_sections("Analysis and RD for login")
        # Should not have duplicates
        assert len(sections) == len(set(sections))

    def test_unknown_task_returns_empty(self, temp_repo_root):
        """Test unknown task returns minimal routing."""
        from routing.standard_loader import StandardLoader

        loader = StandardLoader(temp_repo_root)
        sections = loader.get_task_sections("Random unrelated task xyz")
        # May return empty or minimal
        assert isinstance(sections, list)


class TestPhaseGateEnforcement:
    """Test phase gate enforcement with Human Approval behavior."""

    @pytest.mark.asyncio
    async def test_bd_task_blocked_without_requirement_approval(self, agent_config, temp_repo_root):
        """Test BD task is blocked without Requirement Approval."""
        from core.agent import SDLCBaseAgent

        with patch('core.agent.BoundedExecutor') as mock_executor:
            mock_executor.return_value = MagicMock()

            agent = SDLCBaseAgent(config=agent_config, repo_root=temp_repo_root)

            # Mock the executor to not actually call LLM
            agent.executor.execute = MagicMock()

            result = await agent.run("Create basic design for login")

            # Should be blocked at phase gate
            assert result.success is False
            assert result.execution_result.value == "error"
            assert "phase gate blocked" in result.error.lower() or "requires requirement approval" in result.error.lower()

    @pytest.mark.asyncio
    async def test_dd_task_blocked_without_requirement_approval(self, agent_config, temp_repo_root):
        """Test DD task is blocked without Requirement Approval."""
        from core.agent import SDLCBaseAgent

        with patch('core.agent.BoundedExecutor') as mock_executor:
            mock_executor.return_value = MagicMock()

            agent = SDLCBaseAgent(config=agent_config, repo_root=temp_repo_root)

            result = await agent.run("Create detailed design OpenAPI schema for login")

            assert result.success is False
            assert "phase gate blocked" in result.error.lower()

    @pytest.mark.asyncio
    async def test_code_task_blocked_without_design_approval(self, agent_config, temp_repo_root):
        """Test Code task is blocked without Design Review + Human Approval."""
        from core.agent import SDLCBaseAgent

        with patch('core.agent.BoundedExecutor') as mock_executor:
            mock_executor.return_value = MagicMock()

            agent = SDLCBaseAgent(config=agent_config, repo_root=temp_repo_root)

            result = await agent.run("Implement login endpoint")

            assert result.success is False
            assert "phase gate blocked" in result.error.lower()
            assert "design review" in result.error.lower() or "human approval" in result.error.lower()

    @pytest.mark.asyncio
    async def test_test_task_blocked_without_design_approval(self, agent_config, temp_repo_root):
        """Test Test task is blocked without Design Review + Human Approval."""
        from core.agent import SDLCBaseAgent

        with patch('core.agent.BoundedExecutor') as mock_executor:
            mock_executor.return_value = MagicMock()

            agent = SDLCBaseAgent(config=agent_config, repo_root=temp_repo_root)

            result = await agent.run("Write unit tests for login")

            assert result.success is False
            assert "phase gate blocked" in result.error.lower()

    @pytest.mark.asyncio
    async def test_ci_cd_task_blocked_without_code_approval(self, agent_config, temp_repo_root):
        """Test CI/CD task is blocked without Code/Test Review + Human Approval."""
        from core.agent import SDLCBaseAgent

        with patch('core.agent.BoundedExecutor') as mock_executor:
            mock_executor.return_value = MagicMock()

            agent = SDLCBaseAgent(config=agent_config, repo_root=temp_repo_root)

            result = await agent.run("Deploy to staging via CI/CD pipeline")

            assert result.success is False
            assert "phase gate blocked" in result.error.lower()

    @pytest.mark.asyncio
    async def test_rd_task_blocked_without_analysis_approval(self, agent_config, temp_repo_root):
        """Test RD task is blocked without Analysis/Q&A Human Approval."""
        from core.agent import SDLCBaseAgent

        with patch('core.agent.BoundedExecutor') as mock_executor:
            mock_executor.return_value = MagicMock()

            agent = SDLCBaseAgent(config=agent_config, repo_root=temp_repo_root)

            result = await agent.run("Create requirement definition for login")

            assert result.success is False
            assert "phase gate blocked" in result.error.lower()

    @pytest.mark.asyncio
    async def test_analysis_task_not_blocked(self, agent_config, temp_repo_root):
        """Test Analysis task is not blocked (entry phase)."""
        from core.agent import SDLCBaseAgent

        with patch('core.agent.BoundedExecutor') as mock_executor:
            mock_executor.return_value = MagicMock()

            agent = SDLCBaseAgent(config=agent_config, repo_root=temp_repo_root)

            # Mock successful execution
            from core.execution import AgentResult, ExecutionResult, LLMUsage
            async def mock_execute(prompt, system_instruction=None, include_history=True):
                return AgentResult(True, "Analysis result", usage=LLMUsage(total_tokens=100))

            agent.executor.execute = mock_execute

            result = await agent.run("Analyze login requirements")

            # Analysis phase should not be blocked
            # (though other checks like scope/guessing could still fail)
            assert result.success is True or "phase gate" not in result.error.lower()


class TestCommonEntryLazyLoading:
    """Test Common Entry loads once and task-relevant sections load on demand."""

    def test_common_entry_loads_once(self, agent_config, temp_repo_root):
        """Test common entry is cached after first load."""
        from routing.mvp_context import MVPContextLoader

        loader = MVPContextLoader(temp_repo_root)
        ctx1 = loader.load_common_entry()
        ctx2 = loader.load_common_entry()

        # Should return same cached context
        assert ctx1 is ctx2
        assert ctx1.context_content == ctx2.context_content

    def test_task_sections_cached_in_context(self, agent_config, temp_repo_root):
        """Test task sections are stored in context after resolve_task_scope."""
        from routing.mvp_context import MVPContextLoader

        loader = MVPContextLoader(temp_repo_root)
        loader.load_common_entry()

        sections = loader.resolve_task_scope("Create RD for login")
        context = loader.get_context()

        assert context is not None
        assert context.task_sections == sections

    def test_system_prompt_includes_task_sections(self, agent_config, temp_repo_root):
        """Test system prompt includes task-relevant sections when resolved."""
        from routing.mvp_context import MVPContextLoader

        # Add required standard files for this test
        (temp_repo_root / "standards").mkdir(exist_ok=True)
        (temp_repo_root / "standards" / "rd").mkdir(exist_ok=True)
        (temp_repo_root / "standards" / "rd" / "rd-standard.md").write_text("# RD Standard\n\n## 1\nRD content")
        (temp_repo_root / "standards" / "rd" / "templates.md").write_text("# RD Templates\n\nTemplate content")

        loader = MVPContextLoader(temp_repo_root)
        loader.load_common_entry()
        loader.resolve_task_scope("Create RD for login use case")

        prompt = loader.get_system_prompt()

        # Should include task-relevant sections
        assert "TASK-RELEVANT SECTIONS" in prompt
        assert "RD-STD" in prompt or "RD-TEMPLATES" in prompt


class TestRootAgentIncludesInstructions:
    """Test ADK root_agent includes full instructions."""

    def test_create_root_agent_uses_full_system_prompt(self, agent_config, monkeypatch, temp_repo_root):
        """Test create_root_agent passes full system prompt to LlmAgent."""
        from core.adk_agent import create_root_agent

        monkeypatch.setenv('GEMINI_API_KEY', 'test-key')

        # Capture the instruction passed to ADKBoundedExecutor
        captured_instruction = {}

        from core.adk_agent import ADKBoundedExecutor
        original_init = ADKBoundedExecutor.__init__

        def mock_init(self, *args, **kwargs):
            captured_instruction['agent_instruction'] = kwargs.get('agent_instruction', '')
            # Call original but with minimal setup
            original_init(self, *args, **kwargs)

        monkeypatch.setattr(ADKBoundedExecutor, '__init__', mock_init)

        root = create_root_agent(agent_config)

        # Check instruction was captured and contains agent instructions
        assert 'agent_instruction' in captured_instruction
        instruction = captured_instruction['agent_instruction']

        assert "ROLE: SDLC Agent" in instruction
        assert "SDLC PHASE BOUNDARIES" in instruction
        assert "HUMAN APPROVAL BEHAVIOR" in instruction
        assert "COMMON ENTRY ENFORCEMENT" in instruction

    def test_root_agent_has_correct_name(self, agent_config, monkeypatch):
        """Test root_agent has correct sanitized name."""
        from core.adk_agent import create_root_agent

        monkeypatch.setenv('GEMINI_API_KEY', 'test-key')

        root = create_root_agent(agent_config)

        assert root.name == "test_agent"  # name with hyphens replaced


class TestNoFullRepositoryLoading:
    """Test agent does not load entire repository/Standard unnecessarily."""

    def test_standard_loader_only_loads_requested(self, temp_repo_root):
        """Test StandardLoader only loads explicitly requested standards."""
        from routing.standard_loader import StandardLoader

        loader = StandardLoader(temp_repo_root)

        # Load one standard
        content = loader.load('MVP-CONTEXT')
        assert "MVP Context" in content

        # Cache should only have that one
        assert len(loader._cache) == 1
        assert 'MVP-CONTEXT' in loader._cache

    def test_common_entry_only_loads_required(self, temp_repo_root):
        """Test load_common_entry only loads the 4 required documents."""
        from routing.standard_loader import StandardLoader

        loader = StandardLoader(temp_repo_root)
        common = loader.load_common_entry()

        # Should have exactly 4: MVP-CONTEXT, MVP-RULES, SHARED-README, SHARED-GLOBAL-RULES
        assert len(common) == 4
        assert 'MVP-CONTEXT' in common
        assert 'MVP-RULES' in common
        assert 'SHARED-README' in common
        assert 'SHARED-GLOBAL-RULES' in common

    def test_task_sections_limited_to_routing_table(self, temp_repo_root):
        """Test task sections only include routing table entries, not all standards."""
        from routing.standard_loader import StandardLoader

        loader = StandardLoader(temp_repo_root)
        sections = loader.get_task_sections("Analyze and create RD for login")

        # Should only have analysis and RD standards, not all 12+
        all_standards = set(loader.STANDARD_MAP.keys())
        assert len(sections) < len(all_standards)
        assert "ANALYSIS-STD" in sections
        assert "RD-STD" in sections
        # Should not have unrelated standards
        assert "MVP-WORKFLOW" not in sections
        assert "MVP-TEMPLATES" not in sections


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
