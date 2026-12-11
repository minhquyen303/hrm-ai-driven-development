"""Pytest configuration for SDLC Agent MVP tests."""
import sys
from pathlib import Path

# Add agent to path
sys.path.insert(0, str(Path(__file__).parent.parent))

import pytest
from unittest.mock import MagicMock, AsyncMock


@pytest.fixture
def mock_gemini_response():
    """Mock Gemini API response."""
    response = MagicMock()
    response.text = "Mock response from Gemini"
    response.usage_metadata = MagicMock()
    response.usage_metadata.prompt_token_count = 100
    response.usage_metadata.candidates_token_count = 50
    response.usage_metadata.total_token_count = 150
    return response


@pytest.fixture
def mock_genai(monkeypatch, mock_gemini_response):
    """Mock only ADK's model boundary; execute the real Agent and Runner."""
    from google.adk.models import Gemini
    from google.adk.models.llm_response import LlmResponse
    from google.genai import types

    async def generate(self, llm_request, stream=False):
        yield LlmResponse(
            content=types.Content(role='model', parts=[types.Part(text=mock_gemini_response.text)]),
            usage_metadata=types.GenerateContentResponseUsageMetadata(
                prompt_token_count=100, candidates_token_count=50, total_token_count=150),
        )

    monkeypatch.setattr(Gemini, 'generate_content_async', generate)
    return Gemini


@pytest.fixture
def agent_config():
    """Test agent configuration."""
    from core.config import AgentConfig, ModelConfig, MVPStandardConfig, ExecutionConfig, SecurityConfig, SessionConfig

    return AgentConfig(
        name="test-agent",
        version="0.1.0",
        description="Test agent",
        model=ModelConfig(
            provider="gemini",
            name="gemini-3.5-flash-lite",
            temperature=0.1,
            max_output_tokens=4000,
        ),
        mvp_standard=MVPStandardConfig(
            path="../mvp-standard",
            common_entry=[],
        ),
        execution=ExecutionConfig(
            max_retries=3,
            base_delay_seconds=0.01,  # Fast for tests
            max_tokens_per_call=4000,
            quota_rpm=1000,  # High for tests
            quota_tpm=1000000,
        ),
        security=SecurityConfig(
            workspace_root="..",
            allowed_dirs=["mvp-standard", "shared", "ai", "docs"],
            blocked_patterns=[".env", "secrets.yaml"],
        ),
        session=SessionConfig(
            max_turns=20,
            max_tokens=8000,
        ),
    )


@pytest.fixture
def temp_repo_root(tmp_path):
    """Create temporary repo structure for testing."""
    # Create minimal structure
    (tmp_path / "mvp-standard").mkdir()
    (tmp_path / "shared").mkdir()
    (tmp_path / "ai").mkdir()
    (tmp_path / "docs").mkdir()

    # Create minimal standard files
    (tmp_path / "mvp-standard" / "context.md").write_text("# MVP Context\n\nTest context")
    (tmp_path / "mvp-standard" / "rules.md").write_text("# MVP Rules\n\nTest rules")
    (tmp_path / "shared" / "README.md").write_text("# Shared README\n\n## 4\nSection 4\n## 5\nSection 5\n## 6\nSection 6")
    (tmp_path / "shared" / "global-rules.md").write_text("# Global Rules\n\n## 5\nSection 5")

    return tmp_path