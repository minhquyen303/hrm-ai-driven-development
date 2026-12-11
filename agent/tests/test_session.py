"""Offline tests for M2.4 - Session/Context Management via ADK.

Run with:
    pytest agent/tests/test_session.py -v
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

import pytest
from unittest.mock import MagicMock, AsyncMock, patch, call


class TestADKSessionPersistence:
    """Test ADK session persistence across multiple execute() calls."""

    @pytest.mark.asyncio
    async def test_session_reused_across_executes(self, monkeypatch):
        """Test that ADK session is reused across execute() calls."""
        from core.adk_agent import ADKBoundedExecutor

        executor = ADKBoundedExecutor(
            model_name='gemini-3.5-flash-lite',
            api_key='test-key',
            base_delay_seconds=0,
            quota_rpm=1000,
            quota_tpm=1000000,
        )

        # Mock the runner and session service
        mock_session = MagicMock()
        mock_session.id = 'test-session-123'

        mock_session_service = MagicMock()
        mock_session_service.create_session = AsyncMock(return_value=mock_session)
        mock_session_service.get_session = AsyncMock(return_value=mock_session)

        mock_agent = MagicMock()
        mock_agent.instruction = 'test instruction'

        mock_runner = MagicMock()
        mock_runner.session_service = mock_session_service
        mock_runner.agent = mock_agent

        # Mock run_async to yield a final response
        async def mock_run_async(*args, **kwargs):
            from google.adk.models.llm_response import LlmResponse
            from google.genai import types
            from unittest.mock import MagicMock

            response = MagicMock(spec=LlmResponse)
            response.content = types.Content(role='model', parts=[types.Part(text='Response 1')])
            response.usage_metadata = types.GenerateContentResponseUsageMetadata(
                prompt_token_count=10, candidates_token_count=5, total_token_count=15)
            response.is_final_response = lambda: True
            response.error_code = None
            response.error_message = None
            yield response

        mock_runner.run_async = mock_run_async

        # Patch _get_runner to return our mock AND set executor internals
        def mock_get_runner(include_contents='default'):
            executor._agent = mock_agent
            executor._session_service = mock_session_service
            return mock_runner

        monkeypatch.setattr(executor, '_get_runner', mock_get_runner)

        # First execute
        result1 = await executor.execute('First prompt', include_history=True)
        assert result1.success
        session_id_1 = executor.get_session_id()

        # Second execute - should reuse same session
        result2 = await executor.execute('Second prompt', include_history=True)
        assert result2.success
        session_id_2 = executor.get_session_id()

        # Session ID should be the same (session reused)
        assert session_id_1 == session_id_2 == 'test-session-123'
        # create_session should only be called once
        assert mock_session_service.create_session.call_count == 1

    @pytest.mark.asyncio
    async def test_session_reset_creates_new(self, monkeypatch):
        """Test that reset_session() creates a new session on next execute."""
        from core.adk_agent import ADKBoundedExecutor

        executor = ADKBoundedExecutor(
            model_name='gemini-3.5-flash-lite',
            api_key='test-key',
            base_delay_seconds=0,
            quota_rpm=1000,
            quota_tpm=1000000,
        )

        mock_session = MagicMock()
        mock_session.id = 'test-session-123'

        mock_session_service = MagicMock()
        mock_session_service.create_session = AsyncMock(return_value=mock_session)
        mock_session_service.get_session = AsyncMock(return_value=mock_session)

        mock_agent = MagicMock()
        mock_agent.instruction = 'test instruction'

        mock_runner = MagicMock()
        mock_runner.session_service = mock_session_service
        mock_runner.agent = mock_agent

        async def mock_run_async(*args, **kwargs):
            from google.adk.models.llm_response import LlmResponse
            from google.genai import types
            yield LlmResponse(
                content=types.Content(role='model', parts=[types.Part(text='Response')]),
                usage_metadata=types.GenerateContentResponseUsageMetadata(
                    prompt_token_count=10, candidates_token_count=5, total_token_count=15)
            )

        mock_runner.run_async = mock_run_async

        def mock_get_runner(include_contents='default'):
            executor._agent = mock_agent
            executor._session_service = mock_session_service
            return mock_runner

        monkeypatch.setattr(executor, '_get_runner', mock_get_runner)

        # First execute
        result1 = await executor.execute('First prompt', include_history=True)
        session_id_1 = executor.get_session_id()

        # Reset session
        executor.reset_session()

        # Second execute after reset - should create new session
        first_create_session = mock_session_service.create_session
        mock_session2 = MagicMock()
        mock_session2.id = 'test-session-456'
        mock_session_service.create_session = AsyncMock(return_value=mock_session2)
        mock_session_service.get_session = AsyncMock(return_value=mock_session2)

        result2 = await executor.execute('Second prompt', include_history=True)
        session_id_2 = executor.get_session_id()

        # Session ID should be different (new session created)
        assert session_id_1 != session_id_2
        assert session_id_1 == 'test-session-123'
        assert session_id_2 == 'test-session-456'
        assert first_create_session.call_count + mock_session_service.create_session.call_count == 2

    @pytest.mark.asyncio
    async def test_include_history_false_uses_none(self, monkeypatch):
        """Test that include_history=False uses include_contents='none'."""
        from core.adk_agent import ADKBoundedExecutor

        executor = ADKBoundedExecutor(
            model_name='gemini-3.5-flash-lite',
            api_key='test-key',
            base_delay_seconds=0,
        )

        captured_include_contents = {}

        mock_session = MagicMock()
        mock_session.id = 'test-session-123'

        mock_session_service = MagicMock()
        mock_session_service.create_session = AsyncMock(return_value=mock_session)

        def mock_create_agent(include_contents='default'):
            captured_include_contents['value'] = include_contents
            mock_agent = MagicMock()
            mock_agent.instruction = 'test'
            return mock_agent

        mock_runner = MagicMock()
        mock_runner.session_service = mock_session_service
        mock_runner.agent = MagicMock()

        async def mock_run_async(*args, **kwargs):
            from google.adk.models.llm_response import LlmResponse
            from google.genai import types
            yield LlmResponse(
                content=types.Content(role='model', parts=[types.Part(text='Response')]),
                usage_metadata=types.GenerateContentResponseUsageMetadata(
                    prompt_token_count=10, candidates_token_count=5, total_token_count=15)
            )

        mock_runner.run_async = mock_run_async

        def mock_get_runner(include_contents='default'):
            executor._agent = mock_create_agent(include_contents)
            executor._session_service = mock_session_service
            return mock_runner

        monkeypatch.setattr(executor, '_get_runner', mock_get_runner)
        monkeypatch.setattr(executor, '_create_agent', mock_create_agent)

        # Execute with include_history=False
        await executor.execute('Test prompt', include_history=False)

        # Should have used 'none'
        assert captured_include_contents.get('value') == 'none'

    @pytest.mark.asyncio
    async def test_include_history_true_uses_default(self, monkeypatch):
        """Test that include_history=True uses include_contents='default'."""
        from core.adk_agent import ADKBoundedExecutor

        executor = ADKBoundedExecutor(
            model_name='gemini-3.5-flash-lite',
            api_key='test-key',
            base_delay_seconds=0,
        )

        captured_include_contents = {}

        mock_session = MagicMock()
        mock_session.id = 'test-session-123'

        mock_session_service = MagicMock()
        mock_session_service.create_session = AsyncMock(return_value=mock_session)

        def mock_create_agent(include_contents='default'):
            captured_include_contents['value'] = include_contents
            mock_agent = MagicMock()
            mock_agent.instruction = 'test'
            return mock_agent

        mock_runner = MagicMock()
        mock_runner.session_service = mock_session_service
        mock_runner.agent = MagicMock()

        async def mock_run_async(*args, **kwargs):
            from google.adk.models.llm_response import LlmResponse
            from google.genai import types
            yield LlmResponse(
                content=types.Content(role='model', parts=[types.Part(text='Response')]),
                usage_metadata=types.GenerateContentResponseUsageMetadata(
                    prompt_token_count=10, candidates_token_count=5, total_token_count=15)
            )

        mock_runner.run_async = mock_run_async

        def mock_get_runner(include_contents='default'):
            executor._agent = mock_create_agent(include_contents)
            executor._session_service = mock_session_service
            return mock_runner

        monkeypatch.setattr(executor, '_get_runner', mock_get_runner)
        monkeypatch.setattr(executor, '_create_agent', mock_create_agent)

        # Execute with include_history=True
        await executor.execute('Test prompt', include_history=True)

        # Should have used 'default'
        assert captured_include_contents.get('value') == 'default'


class TestAgentSessionIntegration:
    """Test SDLCBaseAgent session integration."""

    @pytest.mark.asyncio
    async def test_agent_multi_turn_conversation(self, agent_config, temp_repo_root, monkeypatch):
        """Test agent maintains context across multiple run() calls."""
        from core.agent import SDLCBaseAgent
        from core.execution import AgentResult, LLMUsage

        with patch('core.agent.BoundedExecutor') as mock_executor_class:
            mock_executor = AsyncMock()
            mock_executor_class.return_value = mock_executor

            agent = SDLCBaseAgent(config=agent_config, repo_root=temp_repo_root)

            # Mock executor.execute to return different responses
            async def mock_execute(prompt, system_instruction=None, include_history=True):
                # Track that include_history is passed
                if 'first' in prompt.lower():
                    return AgentResult(True, 'First response', usage=LLMUsage(total_tokens=50))
                else:
                    return AgentResult(True, 'Second response with context', usage=LLMUsage(total_tokens=60))

            mock_executor.execute = AsyncMock(side_effect=mock_execute)

            # First turn
            result1 = await agent.run("First task")
            assert result1.success
            assert result1.content == 'First response'

            # Second turn - should pass include_history=True
            result2 = await agent.run("Second task")
            assert result2.success
            assert result2.content == 'Second response with context'

            # Check that execute was called with include_history=True
            calls = mock_executor.execute.call_args_list
            assert len(calls) == 2
            for call_args in calls:
                kwargs = call_args.kwargs
                assert kwargs.get('include_history') is True

    @pytest.mark.asyncio
    async def test_agent_session_summary_includes_adk(self, agent_config, temp_repo_root):
        """Test get_session_summary includes ADK session info."""
        from core.agent import SDLCBaseAgent

        with patch('core.agent.BoundedExecutor') as mock_executor_class:
            mock_executor = MagicMock()
            mock_executor.get_quota_status.return_value = {'remaining_rpm': 15, 'remaining_tpm': 250000}
            mock_executor.get_session_id.return_value = 'adk-session-123'
            mock_executor_class.return_value = mock_executor

            agent = SDLCBaseAgent(config=agent_config, repo_root=temp_repo_root)

            summary = agent.get_session_summary()

            assert 'turns' in summary
            assert 'loaded_standards' in summary
            assert 'quota' in summary
            assert 'adk_session_id' in summary
            assert 'adk_session_active' in summary
            assert summary['adk_session_id'] == 'adk-session-123'
            assert summary['adk_session_active'] is True

    @pytest.mark.asyncio
    async def test_agent_reset_session_clears_both(self, agent_config, temp_repo_root):
        """Test agent.reset_session() clears both local and ADK sessions."""
        from core.agent import SDLCBaseAgent

        with patch('core.agent.BoundedExecutor') as mock_executor_class:
            mock_executor = MagicMock()
            mock_executor.get_quota_status.return_value = {'remaining_rpm': 15, 'remaining_tpm': 250000}
            mock_executor.get_session_id.return_value = 'adk-session-123'
            mock_executor_class.return_value = mock_executor

            agent = SDLCBaseAgent(config=agent_config, repo_root=temp_repo_root)

            # Add some turns
            agent.session.add_turn("user", "test")
            agent.session.add_turn("assistant", "response")

            assert len([m for m in agent.session.history if m.role != 'system']) > 0

            # Reset
            agent.reset_session()

            # Local session should be cleared (only system message remains)
            non_system = [m for m in agent.session.history if m.role != 'system']
            assert len(non_system) == 0

            # ADK executor reset should have been called
            mock_executor.reset_session.assert_called_once()


class TestLocalSessionTokenTrimming:
    """Test local SessionManager token budget trimming preserves system messages."""

    def test_trim_preserves_system_messages(self):
        """Test that trimming by turns preserves system messages."""
        from core.session import SessionManager

        session = SessionManager(max_turns=2, max_tokens=10000)

        # Add system message
        session.add_system_message("System instruction")

        # Add many turns
        for i in range(5):
            session.add_turn("user", f"User message {i}")
            session.add_turn("assistant", f"Assistant response {i}")

        # System message should be preserved
        system_msgs = [m for m in session.history if m.role == "system"]
        assert len(system_msgs) == 1
        assert system_msgs[0].content == "System instruction"

        # Should have max_turns * 2 non-system messages (2 turns = 4 messages)
        non_system = [m for m in session.history if m.role != "system"]
        assert len(non_system) <= 4  # 2 turns max

    def test_trim_by_tokens_preserves_system(self):
        """Test that token-based trimming preserves system messages."""
        from core.session import SessionManager

        session = SessionManager(max_turns=100, max_tokens=50)  # Very small token budget

        # Add system message (long)
        session.add_system_message("X" * 100)  # ~25 tokens

        # Add user/assistant messages
        session.add_turn("user", "A" * 100)  # ~25 tokens
        session.add_turn("assistant", "B" * 100)  # ~25 tokens

        # Total would be ~75 tokens, budget is 50
        # Should trim oldest non-system messages
        non_system = [m for m in session.history if m.role != "system"]
        # At least system should remain
        system_msgs = [m for m in session.history if m.role == "system"]
        assert len(system_msgs) == 1

    def test_clear_preserves_system_messages(self):
        """Test that clear() preserves system messages."""
        from core.session import SessionManager

        session = SessionManager()
        session.add_system_message("System prompt")
        session.add_turn("user", "Hello")
        session.add_turn("assistant", "Hi")

        session.clear()

        # System message should remain
        system_msgs = [m for m in session.history if m.role == "system"]
        assert len(system_msgs) == 1
        assert system_msgs[0].content == "System prompt"

        # Non-system should be cleared
        non_system = [m for m in session.history if m.role != "system"]
        assert len(non_system) == 0

    def test_standard_cache_cleared_on_clear(self):
        """Test that loaded standards cache is cleared on clear()."""
        from core.session import SessionManager

        session = SessionManager()
        session.mark_standard_loaded("MVP-CONTEXT", "Context content")
        session.mark_standard_loaded("MVP-RULES", "Rules content")

        assert session.get_standard("MVP-CONTEXT") == "Context content"

        session.clear()

        assert session.get_standard("MVP-CONTEXT") is None
        assert session.get_standard("MVP-RULES") is None


class TestSessionIsolation:
    """Test session isolation between different agent instances."""

    @pytest.mark.asyncio
    async def test_independent_agents_have_separate_sessions(self, agent_config, temp_repo_root):
        """Test that two agent instances have independent sessions."""
        from core.agent import SDLCBaseAgent

        with patch('core.agent.BoundedExecutor') as mock_executor_class:
            mock_executor1 = MagicMock()
            mock_executor1.get_quota_status.return_value = {'remaining_rpm': 15}
            mock_executor1.get_session_id.return_value = 'session-1'

            mock_executor2 = MagicMock()
            mock_executor2.get_quota_status.return_value = {'remaining_rpm': 15}
            mock_executor2.get_session_id.return_value = 'session-2'

            mock_executor_class.side_effect = [mock_executor1, mock_executor2]

            agent1 = SDLCBaseAgent(config=agent_config, repo_root=temp_repo_root)
            agent2 = SDLCBaseAgent(config=agent_config, repo_root=temp_repo_root)

            # They should have different ADK session IDs
            assert agent1.executor.get_session_id() != agent2.executor.get_session_id()

    @pytest.mark.asyncio
    async def test_session_history_isolation(self, agent_config, temp_repo_root):
        """Test that local session histories are isolated."""
        from core.agent import SDLCBaseAgent

        with patch('core.agent.BoundedExecutor') as mock_executor_class:
            mock_executor = MagicMock()
            mock_executor.get_quota_status.return_value = {'remaining_rpm': 15}
            mock_executor.get_session_id.return_value = 'session-1'
            mock_executor_class.return_value = mock_executor

            agent1 = SDLCBaseAgent(config=agent_config, repo_root=temp_repo_root)
            agent2 = SDLCBaseAgent(config=agent_config, repo_root=temp_repo_root)

            agent1.session.add_turn("user", "Agent 1 task")
            agent2.session.add_turn("user", "Agent 2 task")

            # Histories should be independent
            assert len(agent1.session.history) != len(agent2.session.history) or \
                   agent1.session.history[-1].content != agent2.session.history[-1].content


class TestMandatoryInstructionsPreserved:
    """Test that mandatory instructions are not lost during trimming."""

    def test_system_prompt_contains_mandatory_instructions(self, agent_config, temp_repo_root):
        """Test that system prompt contains all mandatory instruction sections."""
        from core.agent import SDLCBaseAgent

        with patch('core.agent.BoundedExecutor') as mock_executor_class:
            mock_executor = MagicMock()
            mock_executor_class.return_value = mock_executor

            agent = SDLCBaseAgent(config=agent_config, repo_root=temp_repo_root)

            # Get the system prompt that was added to session
            system_msgs = [m for m in agent.session.history if m.role == "system"]
            assert len(system_msgs) == 1

            system_prompt = system_msgs[0].content

            # Verify all mandatory sections present
            assert "AGENT INSTRUCTIONS (MANDATORY" in system_prompt
            assert "ROLE: SDLC Agent" in system_prompt
            assert "RESPONSIBILITIES:" in system_prompt
            assert "SDLC PHASE BOUNDARIES" in system_prompt
            assert "HUMAN APPROVAL BEHAVIOR" in system_prompt
            assert "COMMON ENTRY ENFORCEMENT" in system_prompt
            assert "MVP CONTEXT (MANDATORY)" in system_prompt
            assert "MVP RULES (MANDATORY)" in system_prompt

    def test_trimming_does_not_remove_system_instructions(self, agent_config, temp_repo_root):
        """Test that token/turn trimming never removes system instructions."""
        from core.agent import SDLCBaseAgent

        with patch('core.agent.BoundedExecutor') as mock_executor_class:
            mock_executor = MagicMock()
            mock_executor_class.return_value = mock_executor

            agent = SDLCBaseAgent(config=agent_config, repo_root=temp_repo_root)

            # Add many turns to trigger trimming
            for i in range(50):
                agent.session.add_turn("user", f"Task {i}")
                agent.session.add_turn("assistant", f"Response {i}")

            # System message should still be there
            system_msgs = [m for m in agent.session.history if m.role == "system"]
            assert len(system_msgs) == 1

            system_prompt = system_msgs[0].content

            # All mandatory sections should still be present
            assert "AGENT INSTRUCTIONS (MANDATORY" in system_prompt
            assert "SDLC PHASE BOUNDARIES" in system_prompt
            assert "HUMAN APPROVAL BEHAVIOR" in system_prompt
            assert "YOU MUST NOT:" in system_prompt

    def test_phase_gate_check_still_enforced_after_trimming(self, agent_config, temp_repo_root):
        """Test that phase gate checks work even after history trimming."""
        from core.agent import SDLCBaseAgent

        with patch('core.agent.BoundedExecutor') as mock_executor_class:
            mock_executor = MagicMock()
            mock_executor_class.return_value = mock_executor

            agent = SDLCBaseAgent(config=agent_config, repo_root=temp_repo_root)

            # Add many turns to trigger trimming
            for i in range(50):
                agent.session.add_turn("user", f"Task {i}")
                agent.session.add_turn("assistant", f"Response {i}")

            # Phase gate check should still work (uses mvp_rules, not session history)
            from routing.mvp_rules import GateStatus
            gate_check = agent._check_phase_gate("Create basic design for login", [])

            # Should be BLOCKED because no Requirement Approval evidence
            assert gate_check.status == GateStatus.BLOCKED
            assert "Requirement Approval" in gate_check.message


class TestSecretsQuotaPreserved:
    """Test that M2.2 secrets, quota, execution controls are preserved."""

    @pytest.mark.asyncio
    async def test_quota_tracking_works_across_turns(self, agent_config, temp_repo_root, monkeypatch):
        """Test quota is tracked across multiple turns."""
        from core.agent import SDLCBaseAgent
        from core.execution import AgentResult, ExecutionResult, LLMUsage

        with patch('core.agent.BoundedExecutor') as mock_executor_class:
            mock_executor = MagicMock()
            mock_executor.get_quota_status.return_value = {'remaining_rpm': 15, 'remaining_tpm': 250000}
            mock_executor.get_session_id.return_value = 'session-1'

            call_count = [0]
            async def mock_execute(prompt, system_instruction=None, include_history=True):
                call_count[0] += 1
                # Simulate quota decreasing
                mock_executor.get_quota_status.return_value = {
                    'remaining_rpm': 15 - call_count[0],
                    'remaining_tpm': 250000 - call_count[0] * 100
                }
                return AgentResult(True, f'Response {call_count[0]}', usage=LLMUsage(total_tokens=100))

            mock_executor.execute = mock_execute
            mock_executor_class.return_value = mock_executor

            agent = SDLCBaseAgent(config=agent_config, repo_root=temp_repo_root)

            # First turn
            result1 = await agent.run("Task 1")
            quota1 = agent.get_quota_status()

            # Second turn
            result2 = await agent.run("Task 2")
            quota2 = agent.get_quota_status()

            # Quota should have decreased
            assert quota2['remaining_rpm'] < quota1['remaining_rpm']
            assert quota2['remaining_tpm'] < quota1['remaining_tpm']

    @pytest.mark.asyncio
    async def test_secret_redaction_in_executor(self, agent_config, temp_repo_root, monkeypatch):
        """Test that secret redaction is handled by executor callbacks."""
        from core.adk_agent import ADKBoundedExecutor

        executor = ADKBoundedExecutor(
            model_name='gemini-3.5-flash-lite',
            api_key='test-secret-key-123',
            base_delay_seconds=0,
        )

        # Test _sanitize method
        text_with_key = "My key is test-secret-key-123 and another value"
        sanitized = executor._sanitize(text_with_key)

        assert 'test-secret-key-123' not in sanitized
        assert '[REDACTED]' in sanitized


class TestIncludeContentsBehavior:
    """Test include_contents behavior for M2.4."""

    def test_root_agent_uses_include_contents_default(self, agent_config, monkeypatch):
        """Test that create_root_agent uses include_contents='default'."""
        from core.adk_agent import create_root_agent

        monkeypatch.setenv('GEMINI_API_KEY', 'test-key')

        captured = {}

        from core.adk_agent import ADKBoundedExecutor
        original_create_agent = ADKBoundedExecutor._create_agent

        def mock_create_agent(self, include_contents='default'):
            captured['include_contents'] = include_contents
            return original_create_agent(self, include_contents)

        monkeypatch.setattr(ADKBoundedExecutor, '_create_agent', mock_create_agent)

        root = create_root_agent(agent_config)

        # Should use 'default' for CLI/Web multi-turn
        assert captured.get('include_contents') == 'default'

    def test_executor_default_include_history_true(self, agent_config, monkeypatch):
        """Test that executor.execute defaults to include_history=True."""
        from core.adk_agent import ADKBoundedExecutor

        executor = ADKBoundedExecutor(
            model_name='gemini-3.5-flash-lite',
            api_key='test-key',
            base_delay_seconds=0,
        )

        captured = {}

        mock_session = MagicMock()
        mock_session.id = 'test-session'

        mock_session_service = MagicMock()
        mock_session_service.create_session = AsyncMock(return_value=mock_session)

        mock_runner = MagicMock()
        mock_runner.session_service = mock_session_service
        mock_runner.agent = MagicMock()

        async def mock_run_async(*args, **kwargs):
            from google.adk.models.llm_response import LlmResponse
            from google.genai import types
            yield LlmResponse(
                content=types.Content(role='model', parts=[types.Part(text='Response')]),
                usage_metadata=types.GenerateContentResponseUsageMetadata(
                    prompt_token_count=10, candidates_token_count=5, total_token_count=15)
            )

        mock_runner.run_async = mock_run_async

        def mock_get_runner(include_contents='default'):
            captured['include_contents'] = include_contents
            executor._agent = mock_runner.agent
            executor._session_service = mock_session_service
            return mock_runner

        monkeypatch.setattr(executor, '_get_runner', mock_get_runner)

        import asyncio
        asyncio.run(executor.execute('Test prompt'))  # No include_history arg

        # Default should be True (include_contents='default')
        assert captured.get('include_contents') == 'default'


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
