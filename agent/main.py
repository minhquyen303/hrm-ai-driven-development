#!/usr/bin/env python3
"""SDLC Agent MVP - Main Entry Point."""
import asyncio
import sys
from pathlib import Path

# Add agent to path
sys.path.insert(0, str(Path(__file__).parent))

from core.agent import SDLCBaseAgent, main as agent_main


def cli():
    """Command-line interface."""
    if len(sys.argv) < 2:
        print("SDLC Agent MVP - Single Agent for Login MVP Support")
        print()
        print("Usage:")
        print("  python -m agent <task>           Run agent on task")
        print("  python -m agent --version        Show version")
        print("  python -m agent --quota          Show quota status")
        print()
        print("Examples:")
        print("  python -m agent \"Analyze login requirements\"")
        print("  python -m agent \"Create RD for D01 Auth\"")
        sys.exit(0)

    if sys.argv[1] in ('--version', '-v'):
        print("SDLC Agent MVP v0.1.0")
        sys.exit(0)

    if sys.argv[1] == '--quota':
        # Quick quota check without full run
        try:
            agent = SDLCBaseAgent()
            print(f"Model: {agent.config.model.name}")
            print(f"Quota: {agent.get_quota_status()}")
        except Exception as e:
            print(f"Error: {e}")
        sys.exit(0)

    # Run agent on task
    asyncio.run(agent_main())


if __name__ == "__main__":
    cli()