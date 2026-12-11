"""Regression evidence for FIND-M2-2-R2-001 using the real ADK runtime."""
from unittest.mock import patch

import pytest
from google.adk.models import Gemini
from google.adk.models.llm_response import LlmResponse
from google.adk.runners import Runner
from google.adk.cli.utils.agent_loader import AgentLoader
from google.genai import types

from core.adk_agent import ADKBoundedExecutor, create_root_agent
from core.execution import BoundedExecutor, ExecutionResult


def response(text='ADK response', tokens=12):
    return LlmResponse(
        content=types.Content(role='model', parts=[types.Part(text=text)]),
        usage_metadata=types.GenerateContentResponseUsageMetadata(
            prompt_token_count=7, candidates_token_count=5, total_token_count=tokens))


def executor(**kwargs):
    return ADKBoundedExecutor(model_name='gemini-3.5-flash-lite', api_key='test-key',
                              base_delay_seconds=0, **kwargs)


@pytest.mark.asyncio
async def test_real_runner_instructions_usage_and_cleanup(monkeypatch):
    seen=[]
    async def generate(self, llm_request, stream=False):
        seen.append(llm_request)
        yield response('first')
        yield response('second', 0)
    monkeypatch.setattr(Gemini, 'generate_content_async', generate)
    ex=executor(agent_instruction='original')
    original=Runner.run_async
    runs=[]
    async def observe(self, **kwargs):
        runs.append(kwargs)
        async for event in original(self, **kwargs):
            yield event
    monkeypatch.setattr(Runner, 'run_async', observe)
    result=await ex.execute('hello', system_instruction='override governance')
    assert result.success and result.content == 'firstsecond'
    assert result.usage.total_tokens == 12
    assert 'override governance' in str(seen[0].config.system_instruction)
    assert runs[0]['run_config'].max_llm_calls == 1
    assert ex.get_quota_status()['remaining_rpm'] == 14
    assert ex.get_quota_status()['remaining_tpm'] == 250000-12
    assert ex._session_id is None
    assert not (await ex._session_service.list_sessions(app_name='agent',user_id=ex._user_id)).sessions


@pytest.mark.asyncio
async def test_quota_blocks_before_model(monkeypatch):
    async def forbidden(*args, **kwargs):
        raise AssertionError('Provider must not be called')
        yield
    monkeypatch.setattr(Gemini,'generate_content_async',forbidden)
    result=await executor(quota_rpm=0).execute('hello')
    assert not result.success and result.execution_result == ExecutionResult.QUOTA_EXCEEDED


@pytest.mark.asyncio
@pytest.mark.parametrize('error,expected', [
    ('429 RESOURCE_EXHAUSTED quota', ExecutionResult.QUOTA_EXCEEDED),
    ('temporary provider failure', ExecutionResult.MAX_RETRIES)])
async def test_retries_bounded_and_failed_requests_counted(monkeypatch,error,expected):
    calls=[]
    async def generate(self,llm_request,stream=False):
        calls.append(1)
        raise RuntimeError(error)
        yield
    monkeypatch.setattr(Gemini,'generate_content_async',generate)
    ex=executor(max_retries=3)
    result=await ex.execute('hello')
    assert not result.success and result.execution_result == expected
    assert len(calls)==3 and result.retries==2
    assert ex.get_quota_status()['remaining_rpm']==12


@pytest.mark.asyncio
async def test_retry_cannot_bypass_quota(monkeypatch):
    calls=[]
    async def generate(self,llm_request,stream=False):
        calls.append(1)
        raise RuntimeError('429 quota')
        yield
    monkeypatch.setattr(Gemini,'generate_content_async',generate)
    ex=executor(max_retries=3,quota_rpm=1)
    result=await ex.execute('hello')
    assert not result.success and result.execution_result==ExecutionResult.QUOTA_EXCEEDED
    assert len(calls)==1


@pytest.mark.asyncio
async def test_error_secret_is_redacted(monkeypatch):
    async def generate(self,llm_request,stream=False):
        raise RuntimeError('credentials test-key')
        yield
    monkeypatch.setattr(Gemini,'generate_content_async',generate)
    result=await executor(max_retries=1).execute('hello')
    assert 'test-key' not in result.error
    assert '[REDACTED]' in result.error


@pytest.mark.asyncio
async def test_no_empty_response_pass(monkeypatch):
    async def generate(self,llm_request,stream=False):
        yield LlmResponse(error_code='blocked',error_message='Request blocked')
    monkeypatch.setattr(Gemini,'generate_content_async',generate)
    result=await executor(max_retries=1).execute('hello')
    assert not result.success and 'blocked' in result.error


@pytest.mark.asyncio
async def test_timeout_is_not_retried(monkeypatch):
    calls=[]
    async def generate(self,llm_request,stream=False):
        calls.append(1)
        raise TimeoutError()
        yield
    monkeypatch.setattr(Gemini,'generate_content_async',generate)
    result=await executor().execute('hello')
    assert not result.success and result.execution_result==ExecutionResult.ERROR
    assert len(calls)==1 and 'timed out' in result.error


@pytest.mark.asyncio
async def test_custom_tools_remain_pending():
    ex=executor()
    result=await ex.execute('hello',tools=[object()])
    assert not result.success and 'M2.5' in result.error
    assert ex.get_quota_status()['remaining_rpm']==15


def test_root_loader_and_configuration(agent_config,monkeypatch):
    from pathlib import Path
    monkeypatch.setenv('GEMINI_API_KEY','test-key')
    agent_config.model.temperature=0.2
    agent_config.model.max_output_tokens=2000
    root=create_root_agent(agent_config)
    assert root.name=='test_agent'
    assert root.model.model==agent_config.model.name
    assert root.model.retry_options.attempts==1
    assert root.model.client_kwargs['vertexai'] is False
    assert root.generate_content_config.max_output_tokens==2000
    assert root.generate_content_config.temperature==0.2
    assert root.include_contents=='none' and root.tools==[]
    assert root.before_model_callback and root.after_model_callback
    assert 'MVP CONTEXT' in root.instruction
    loaded=AgentLoader(agents_dir=str(Path(__file__).resolve().parents[2])).load_agent('agent')
    assert loaded.name=='sdlc_agent_mvp'
    assert isinstance(BoundedExecutor('gemini-3.5-flash-lite','test-key'),ADKBoundedExecutor)


@pytest.mark.asyncio
async def test_root_callbacks_enforce_quota_and_redact(agent_config,monkeypatch):
    from google.adk.sessions import InMemorySessionService
    monkeypatch.setenv('GEMINI_API_KEY','test-key')
    agent_config.execution.quota_rpm=1
    calls=[]
    async def generate(self,llm_request,stream=False):
        calls.append(1)
        yield response('credential test-key')
    monkeypatch.setattr(Gemini,'generate_content_async',generate)
    root=create_root_agent(agent_config)
    service=InMemorySessionService()
    runner=Runner(app_name='agent',agent=root,session_service=service)
    session=await service.create_session(app_name='agent',user_id='test')
    events=[e async for e in runner.run_async(user_id='test',session_id=session.id,
                 new_message=types.Content(role='user',parts=[types.Part(text='hello')]))]
    assert 'test-key' not in str(events[-1].content)
    assert '[REDACTED]' in str(events[-1].content)
    with pytest.raises(Exception,match='quota exceeded'):
        async for _ in runner.run_async(user_id='test',session_id=session.id,
                 new_message=types.Content(role='user',parts=[types.Part(text='again')])):
            pass
    assert len(calls)==1
