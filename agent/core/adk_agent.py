"""Bounded Google ADK runtime for the M2.2/M2.4/M2.5 agent (multi-turn session + custom tools)."""
import asyncio
from pathlib import Path
from typing import Optional

from google.adk.agents import LlmAgent
from google.adk.agents.run_config import RunConfig
from google.adk.models import Gemini
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.adk.tools import FunctionTool
from google.adk.workflow import NodeTimeoutError
from google.genai import types

from core.config import AgentConfig, get_gemini_api_key
from core.execution import AgentResult, ExecutionResult, LLMUsage, QuotaTracker, QuotaExceededError
from core.security import SecurityEnforcer
from routing.mvp_context import MVPContextLoader
from tools import create_tool_registry


class ADKBoundedExecutor:
    """Run through ADK; keep model, retry, output and local quota bounds.

    M2.4: Supports persistent multi-turn sessions via ADK InMemorySessionService.
    Session is created on first execute() and reused for subsequent turns.
    include_contents='all' enables conversation history replay.

    M2.5: Supports custom FunctionTools via tool registry.
    """

    # Maximum conversation history turns to send to model (token budget protection)
    MAX_HISTORY_TURNS = 10

    def __init__(self, model_name, api_key, max_retries=3, base_delay_seconds=2.0,
                 max_tokens_per_call=4000, quota_rpm=15, quota_tpm=250000,
                 agent_instruction='', temperature=0.1,
                 workspace_root: Optional[Path] = None,
                 allowed_dirs: Optional[list[Path]] = None):
        self.model_name = model_name
        self.api_key = api_key
        self.max_retries = max_retries
        self.base_delay = base_delay_seconds
        self.max_tokens_per_call = max_tokens_per_call
        self.temperature = temperature
        self.quota_tracker = QuotaTracker(quota_rpm, quota_tpm)
        self.agent_instruction = agent_instruction
        self._agent = None
        self._runner = None
        self._session_service = None
        self._session_id = None
        self._user_id = 'sdlc-agent-user'
        self._app_name = 'agent'

        # Initialize security enforcer and tool registry
        repo_root = Path(__file__).resolve().parents[2]
        if workspace_root is None:
            workspace_root = repo_root
        if allowed_dirs is None:
            allowed_dirs = []
        self._security = SecurityEnforcer(workspace_root, allowed_dirs)
        self._tool_registry = create_tool_registry(workspace_root, allowed_dirs)

    def _sanitize(self, text):
        if self.api_key:
            text = text.replace(self.api_key, '[REDACTED]')
        return self._security.sanitize_output(text)

    def _before_model(self, callback_context, llm_request):
        # Reserve every attempted request, including failures/retries. SDK
        # retries are disabled below so they cannot bypass this accounting.
        if not self.quota_tracker.can_call():
            raise QuotaExceededError('Free tier quota exceeded (RPM/TPM)')
        self.quota_tracker.record_call(LLMUsage())
        return None

    def _after_model(self, callback_context, llm_response):
        usage = self._extract_usage(llm_response)
        self.quota_tracker.record_call(usage, count_request=False)
        if llm_response.content:
            for part in llm_response.content.parts or []:
                if part.text:
                    part.text = self._sanitize(part.text)
        if llm_response.error_message:
            llm_response.error_message = self._sanitize(llm_response.error_message)
        return None

    def _create_agent(self, include_contents: str = 'default', tools: Optional[list[FunctionTool]] = None):
        """Create LlmAgent with specified include_contents setting and tools.

        Args:
            include_contents: 'default' for multi-turn history, 'none' for stateless
            tools: List of ADK FunctionTools
        """
        agent_kwargs = dict(
            name='sdlc_agent',
            model=Gemini(
                model=self.model_name,
                client_kwargs={'api_key': self.api_key, 'vertexai': False},
                retry_options=types.HttpRetryOptions(attempts=1),
            ),
            instruction=self.agent_instruction,
            include_contents=include_contents,
            timeout=180,
            generate_content_config=types.GenerateContentConfig(
                max_output_tokens=self.max_tokens_per_call,
                temperature=self.temperature,
            ),
            before_model_callback=self._before_model,
            after_model_callback=self._after_model,
        )
        if tools:
            agent_kwargs['tools'] = tools
        return LlmAgent(**agent_kwargs)

    def _get_runner(self, include_contents: str = 'default', tools: Optional[list[FunctionTool]] = None):
        """Get or create runner with session service.

        Args:
            include_contents: 'default' to enable multi-turn history, 'none' for stateless
            tools: List of ADK FunctionTools
        """
        # Key runner by include_contents and tools presence
        runner_key = f"{include_contents}:{len(tools) if tools else 0}"
        if not hasattr(self, '_runners'):
            self._runners = {}

        if runner_key not in self._runners:
            self._session_service = InMemorySessionService()
            self._agent = self._create_agent(include_contents=include_contents, tools=tools)
            self._runners[runner_key] = Runner(
                app_name=self._app_name,
                agent=self._agent,
                session_service=self._session_service
            )
        return self._runners[runner_key]

    @staticmethod
    def _extract_usage(event):
        metadata = getattr(event, 'usage_metadata', None)
        if metadata is None:
            return LLMUsage()
        return LLMUsage(
            prompt_tokens=metadata.prompt_token_count or 0,
            completion_tokens=metadata.candidates_token_count or 0,
            total_tokens=metadata.total_token_count or 0,
        )

    async def _get_or_create_session(self, runner: Runner):
        """Get existing session or create new one for multi-turn continuity."""
        if self._session_id is not None:
            # Try to get existing session
            try:
                session = await runner.session_service.get_session(
                    app_name=self._app_name, user_id=self._user_id, session_id=self._session_id)
                if session is not None:
                    return session
            except Exception:
                pass  # Session not found, create new

        # Create new session
        session = await runner.session_service.create_session(
            app_name=self._app_name, user_id=self._user_id)
        self._session_id = session.id
        return session

    async def execute(self, prompt: str, system_instruction: Optional[str] = None,
                      tools: Optional[list[str]] = None, include_history: bool = True) -> AgentResult:
        """Execute a turn with optional multi-turn history and custom tools.

        Args:
            prompt: User prompt for this turn
            system_instruction: Optional system instruction override
            tools: List of tool names to enable (from tool registry)
            include_history: If True, use include_contents='all' for multi-turn.
                           If False, use include_contents='none' for stateless.
        """
        if not self.quota_tracker.can_call():
            return AgentResult(False, '', error='Free tier quota exceeded (RPM/TPM)',
                               execution_result=ExecutionResult.QUOTA_EXCEEDED)
        if not self.api_key or self.api_key == 'test-key':
            # Mocked model tests may use test-key; ADK itself never selects a
            # different provider/model or paid fallback.
            if not self.api_key:
                return AgentResult(False, '', error='GEMINI_API_KEY is not configured',
                                   execution_result=ExecutionResult.ERROR)

        # Resolve tool names to FunctionTools
        function_tools = []
        if tools:
            for tool_name in tools:
                tool = self._tool_registry.get_function_tool(tool_name)
                if tool:
                    function_tools.append(tool)
                else:
                    return AgentResult(False, '', error=f'Unknown tool: {tool_name}',
                                       execution_result=ExecutionResult.ERROR)

        include_contents = 'default' if include_history else 'none'
        last_error = ''
        usage = LLMUsage()

        for attempt in range(self.max_retries):
            runner = self._get_runner(include_contents=include_contents, tools=function_tools)
            self._agent.instruction = system_instruction or self.agent_instruction
            session = await self._get_or_create_session(runner)

            try:
                final_parts = []
                async with asyncio.timeout(180):
                    async for event in runner.run_async(
                        user_id=self._user_id, session_id=session.id,
                        new_message=types.Content(role='user', parts=[types.Part(text=prompt)]),
                        # Allow bounded tool round trips and a final model answer.
                        run_config=RunConfig(max_llm_calls=5 if function_tools else 1),
                    ):
                        usage = usage + self._extract_usage(event)
                        if event.error_code in ('NodeTimeoutError', 'TimeoutError'):
                            raise TimeoutError('ADK execution timed out')
                        if event.error_code == 'QuotaExceededError':
                            raise QuotaExceededError(event.error_message or 'Free tier quota exceeded')
                        if event.error_code:
                            raise RuntimeError(event.error_message or event.error_code)
                        if event.is_final_response() and event.content:
                            final_parts.extend(part.text for part in event.content.parts or []
                                               if part.text and not part.thought)
                content = ''.join(final_parts)
                if not content:
                    return AgentResult(False, '', usage=usage,
                                       error='ADK returned no final text response',
                                       execution_result=ExecutionResult.ERROR, retries=attempt)
                return AgentResult(True, self._sanitize(content), usage=usage, retries=attempt)
            except Exception as exc:
                last_error = self._sanitize(str(exc))
                if isinstance(exc, (TimeoutError, NodeTimeoutError)):
                    return AgentResult(False, '', usage=usage, error='ADK execution timed out; no automatic retry',
                                       execution_result=ExecutionResult.ERROR, retries=attempt)
                is_quota = isinstance(exc, QuotaExceededError) or any(
                    marker in str(exc).lower() for marker in
                    ('rate limit', 'quota', '429', 'resource exhausted'))
                if isinstance(exc, QuotaExceededError) or not self.quota_tracker.can_call():
                    return AgentResult(False, '', usage=usage, error=last_error,
                                       execution_result=ExecutionResult.QUOTA_EXCEEDED, retries=attempt)
                if attempt == self.max_retries - 1:
                    return AgentResult(False, '', usage=usage, error=last_error,
                                       execution_result=(ExecutionResult.QUOTA_EXCEEDED if is_quota
                                                         else ExecutionResult.MAX_RETRIES), retries=attempt)
                await asyncio.sleep(self.base_delay * (2 ** attempt))

        return AgentResult(False, '', error=last_error or 'No execution attempts configured',
                           execution_result=ExecutionResult.MAX_RETRIES)

    def get_quota_status(self):
        return dict(remaining_rpm=self.quota_tracker.get_remaining_rpm(),
                    remaining_tpm=self.quota_tracker.get_remaining_tpm(),
                    rpm_limit=self.quota_tracker.rpm_limit, tpm_limit=self.quota_tracker.tpm_limit)

    def reset_session(self):
        """Reset session state for new conversation."""
        self._session_id = None
        self._runners = {}
        self._agent = None
        self._session_service = None

    async def get_session_history(self) -> list:
        """Get conversation history from ADK session (for inspection/debugging)."""
        if self._session_id is None or self._session_service is None:
            return []
        try:
            session = await self._session_service.get_session(
                app_name=self._app_name, user_id=self._user_id, session_id=self._session_id)
            if session and session.events:
                return list(session.events)
        except Exception:
            pass
        return []

    def get_session_id(self) -> Optional[str]:
        """Get current session ID."""
        return self._session_id

    def list_available_tools(self) -> list[str]:
        """List available tool names."""
        return self._tool_registry.list_tools()


def create_root_agent(config: AgentConfig) -> LlmAgent:
    """ADK CLI/Web root uses the same bounded, secret-safe model callbacks.

    For CLI/Web, we use include_contents='all' to enable multi-turn conversation.
    """
    repo_root = Path(__file__).resolve().parents[2]
    context = MVPContextLoader(repo_root)
    context.load_common_entry()

    # Build workspace root and allowed dirs from config
    workspace_root = repo_root / config.security.workspace_root
    allowed_dirs = [repo_root / d for d in config.security.allowed_dirs]

    executor = ADKBoundedExecutor(
        model_name=config.model.name, api_key=get_gemini_api_key(),
        max_retries=config.execution.max_retries,
        base_delay_seconds=config.execution.base_delay_seconds,
        max_tokens_per_call=min(config.model.max_output_tokens, config.execution.max_tokens_per_call),
        quota_rpm=config.execution.quota_rpm, quota_tpm=config.execution.quota_tpm,
        agent_instruction=context.get_system_prompt(), temperature=config.model.temperature,
        workspace_root=workspace_root, allowed_dirs=allowed_dirs,
    )
    agent = executor._create_agent(include_contents='default', tools=executor._tool_registry.get_function_tools())
    agent.name = config.name.replace('-', '_')
    agent.description = config.description
    return agent