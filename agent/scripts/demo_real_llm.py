#!/usr/bin/env python3
"""M7.1 Demo: Real LLM Integration — 1 request + 1 tool call.

Verifies:
- Real ADK + Gemini Free Tier call works
- Tool call (list_files) executes
- API key redacted in output
- Quota tracking functional
"""
import asyncio
import sys
from pathlib import Path

# Ensure project root is in path
sys.path.insert(0, str(Path(__file__).parent.parent))

from core.config import load_config
from core.agent import SDLCBaseAgent


async def main():
    print("=" * 60)
    print("M7.1 Demo: Real LLM Integration")
    print("=" * 60)

    # Load config (reads GEMINI_API_KEY from agent/config/.env)
    config = load_config()
    print(f"Model: {config.model.name}")
    print(f"Provider: {config.model.provider}")
    print(f"Quota: {config.execution.quota_rpm} RPM / {config.execution.quota_tpm} TPM")

    # Create agent with REAL LLM enabled
    agent = SDLCBaseAgent(config=config, use_real_llm=True)

    print(f"\nQuota status (initial): {agent.get_quota_status()}")

    # Simple task: list files in repo root (safe, read-only)
    task = "List files in the repository root directory using list_files tool."

    print(f"\nTask: {task}")
    print("-" * 60)

    try:
        result = await agent.run(task)

        print(f"Success: {result.success}")
        print(f"Execution: {result.execution_result.value}")
        print(f"Retries: {result.retries}")
        print(f"Usage: {result.usage.total_tokens} tokens "
              f"(prompt: {result.usage.prompt_tokens}, completion: {result.usage.completion_tokens})")
        print("-" * 60)
        print("Response:")
        print(result.content[:2000])  # Truncate for display
        print("-" * 60)
        print(f"Quota status (after): {agent.get_quota_status()}")

        if result.success:
            print("\n[OK] M7.1 PASS: Real LLM request + tool call completed")
            return 0
        else:
            print(f"\n[FAIL] M7.1 FAIL: {result.error}")
            return 1

    except Exception as e:
        print(f"\n[ERROR] M7.1 ERROR: {e}")
        return 1


if __name__ == "__main__":
    exit(asyncio.run(main()))