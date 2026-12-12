#!/usr/bin/env python3
"""Run BD Phase for D01 Login MVP with Real LLM."""
import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from core.config import load_config
from core.agent import SDLCBaseAgent


async def run_bd():
    config = load_config()
    repo_root = Path(r'c:\Users\minhq\Downloads\HRM-Project\hrm-ai-driven-development')
    agent = SDLCBaseAgent(config=config, use_real_llm=True, repo_root=repo_root)

    task = """Create BD-D01-AUTH v0.2 (Basic Design) for D01 Login MVP based on approved RD-D01-AUTH v0.1.

REQUIRED UPDATES (from RR-RD-D01-AUTH-001 findings + QA-D01-23):
1. FIND-01: BD-D01-03 Logout Flow -- add audit log entry structure: {event: LOGOUT, accountId, timestamp, requestId?}
2. FIND-02: BD-D01-05 Account Status -- specify Enable (INACTIVE to ACTIVE) does NOT change token_version; only disable increments
2. FIND-03: BD-D01-04 AuthZ -- add PERM-D01-AUTH Sec 3-9 resource groups reference (Employee, Department, Position, Request, Profile/Account, Auth, Audit Log)
4. FIND-04: BD-D01-04 AuthZ Data Scope -- add note: Managed employees definition per QA-D01-21 (Pending)
5. FIND-05: NFR-D01-04 -- add note: Local/dev HTTP allowed; Production (AWS) requires HTTPS via ALB/CloudFront
6. FIND-06: Add BD-D01-07 Demo Account Seeding UC -- flow: read env vars -> BCrypt hash -> upsert 3 accounts (admin@demo, manager@demo, employee@demo) -> idempotent
7. QA-D01-23 Option A: BD-D01-01 Login Flow -- unknown email: log LOGIN_FAILED (audit, account_id=null), return generic 401, NO persistent counter. Existing accounts: full 5/15min->15min lockout per REQ-D01-11.

Save to docs/bd/d01-auth-bd.md using save_document tool.
Source all claims to RD/REQ/QA IDs. Do not guess."""

    result = await agent.run(task)
    print(f"Success: {result.success}")
    print(f"Execution: {result.execution_result.value}")
    print(f"Error: {result.error}")
    if result.usage:
        print(f"Usage: {result.usage.total_tokens} tokens")
    if result.content:
        print(f"Content: {result.content[:3000]}")
    return result.success


if __name__ == "__main__":
    success = asyncio.run(run_bd())
    sys.exit(0 if success else 1)