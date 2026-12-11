"""Live smoke test for SDLC Agent MVP - requires real API key.

This test is marked as optional and should be run manually:
    pytest agent/tests/test_smoke_live.py -v

Requires:
    - GEMINI_API_KEY in environment or config/.env
    - Internet connection
    - Free Tier quota available

DO NOT run in CI without explicit approval (uses API quota).
"""
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

import pytest


@pytest.mark.skipif(
    not os.getenv('GEMINI_API_KEY'),
    reason="GEMINI_API_KEY not set - skipping live smoke test. "
           "Set it in environment or config/.env to run."
)
class TestLiveSmoke:
    """Live smoke tests with real Gemini API."""

    @pytest.mark.asyncio
    async def test_basic_agent_run(self):
        """Test basic agent execution with live API."""
        from core.agent import SDLCBaseAgent

        agent = SDLCBaseAgent()

        # Simple task
        result = await agent.run("Summarize what MVP Standard is for HRM project")

        assert result.success, f"Agent failed: {result.error}"
        assert result.content, "Empty response"
        assert len(result.content) > 50, "Response too short"
        assert result.usage.total_tokens > 0, "No token usage recorded"

        print(f"\n[OK] Live smoke test PASSED")
        print(f"   Tokens used: {result.usage.total_tokens}")
        print(f"   Retries: {result.retries}")
        print(f"   Response length: {len(result.content)} chars")

    @pytest.mark.asyncio
    async def test_quota_status(self):
        """Test quota status retrieval."""
        from core.agent import SDLCBaseAgent

        agent = SDLCBaseAgent()
        quota = agent.get_quota_status()

        assert 'remaining_rpm' in quota
        assert 'remaining_tpm' in quota
        assert quota['remaining_rpm'] >= 0
        assert quota['remaining_tpm'] >= 0

        print(f"\n[OK] Quota status: {quota}")


def test_api_key_configuration():
    """Test that API key can be loaded from config."""
    from core.config import get_gemini_api_key

    # This may be None if not configured - that's OK for this test
    key = get_gemini_api_key()

    if key:
        assert len(key) > 10, "API key seems too short"
        print(f"\n[OK] API key configured (length: {len(key)})")
    else:
        print("\n[WARNING] API key not configured - live tests will be skipped")
        print("   Copy config/.env.example to config/.env and add your key")


if __name__ == "__main__":
    pytest.main([__file__, "-v", "-s"])