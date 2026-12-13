#!/usr/bin/env python3
"""M7.2 Demo: Real Login SDLC Workflow — Analysis → RD → BD → DD → Code → Test.

Runs the D01 Login workflow through all SDLC phases using real LLM + Agent.
Stops at gates requiring Human Approval that are not yet approved.
Demonstrates local login capability when all approvals are met.

Phase Gates (per MVP Standard workflow.md):
1. Analysis → RD        : Requires Analysis/Q&A Human Approval (MISSING)
2. RD → BD/DD           : Requires Requirement Approval (MISSING)
3. BD/DD → Code         : Requires Design Review + Human Approval (BD Pending, QA-D01-23 open)
4. Code → Test          : Requires Code/Test Review + Human Approval (MISSING)
5. Test → CI/CD         : Requires Code/Test Approval (not in scope for M7.2)

Open Q&A Blockers (QA-D01-AUTH-BD v0.1):
- QA-D01-21: Manager "managed employees" definition
- QA-D01-22: Manager request approval scope
- QA-D01-23: Unknown email login failure counter storage
"""
import asyncio
import sys
from pathlib import Path

# Ensure project root is in path
sys.path.insert(0, str(Path(__file__).parent.parent))

from core.config import load_config
from core.agent import SDLCBaseAgent


async def run_phase(agent: SDLCBaseAgent, phase_name: str, task: str, expected_gate: str = None):
    """Run a single SDLC phase and report results."""
    print(f"\n{'='*60}")
    print(f"PHASE: {phase_name}")
    print(f"{'='*60}")
    print(f"Task: {task}")
    if expected_gate:
        print(f"Expected Gate: {expected_gate}")
    print("-" * 60)

    try:
        result = await agent.run(task)
        print(f"Success: {result.success}")
        print(f"Execution: {result.execution_result.value}")
        print(f"Retries: {result.retries}")
        if result.usage:
            print(f"Usage: {result.usage.total_tokens} tokens "
                  f"(prompt: {result.usage.prompt_tokens}, completion: {result.usage.completion_tokens})")
        print("-" * 60)
        if result.success:
            # Truncate output for readability
            content = result.content[:3000] if len(result.content) > 3000 else result.content
            print(content)
            if len(result.content) > 3000:
                print(f"... [truncated, {len(result.content)} total chars]")
        else:
            print(f"BLOCKED/ERROR: {result.error}")
        print("-" * 60)
        quota = agent.get_quota_status()
        print(f"Quota: RPM {quota['remaining_rpm']}/{quota['rpm_limit']}, "
              f"TPM {quota['remaining_tpm']}/{quota['tpm_limit']}")
        return result
    except Exception as e:
        print(f"[EXCEPTION] {e}")
        return None


async def main():
    print("=" * 60)
    print("M7.2 Demo: Real Login SDLC Workflow")
    print("=" * 60)
    print("Domain: D01 Authentication & Authorization")
    print("Artifacts: REQ-D01-AUTH v0.2 [OK], QA-D01-AUTH v0.2 [OK],")
    print("           RD-D01-AUTH v0.1 [OK], PERM-D01-AUTH v0.1 [OK],")
    print("           BD-D01-AUTH v0.2 [PENDING] Pending Review")
    print("Open Q&A: QA-D01-21, QA-D01-22, QA-D01-23 (BLOCKING)")
    print("Gates: 4 Human Approvals required, 0 currently approved")
    print("=" * 60)

    config = load_config()
    print(f"\nModel: {config.model.name}")
    print(f"Provider: {config.model.provider}")
    print(f"Quota: {config.execution.quota_rpm} RPM / {config.execution.quota_tpm} TPM")

    agent = SDLCBaseAgent(config=config, use_real_llm=True)
    print(f"\nInitial Quota: {agent.get_quota_status()}")

    results = {}

    # PHASE 1: Analysis (no gate blocking - entry point)
    # Extract requirements from approved REQ/QA, identify gaps
    results['analysis'] = await run_phase(
        agent,
        "1. ANALYSIS",
        "Analyze D01 Login requirements from approved artifacts: "
        "REQ-D01-AUTH v0.2 (27 requirements), QA-D01-AUTH v0.2 (20 Q&A resolved), "
        "RequirementDefinition v0.1 (12 IDs, 5 Use Cases, 23 AC, 7 NFR), "
        "PERM doc v0.1 (Permission Matrix). "
        "Identify scope, actors, functions, entities, and open questions. "
        "Source all claims to approved document IDs. Do not guess.",
        expected_gate="Analysis/Q&A Human Approval -> allows RD"
    )

    # PHASE 2: RD - Requirement Definition
    # Gate: Requires Analysis/Q&A Human Approval (MISSING)
    results['rd'] = await run_phase(
        agent,
        "2. REQUIREMENT DEFINITION (RD)",
        "Create RD document for D01 Login based on Analysis phase output. "
        "Include: 5 Use Cases (UC-D01-01..05), 12 RD IDs (RD-D01-01..12), "
        "23 Acceptance Criteria, 7 NFR (NFR-D01-01..07). "
        "Trace each RD to REQ and Q&A IDs. "
        "Save to docs/rd/d01-auth-rd.md using save_document tool. "
        "Requires Analysis/Q&A Human Approval gate.",
        expected_gate="Analysis/Q&A Human Approval (MISSING) → blocks RD"
    )

    # PHASE 3: BD - Basic Design
    # Gate: Requires Requirement Approval (MISSING)
    results['bd'] = await run_phase(
        agent,
        "3. BASIC DESIGN (BD)",
        "Create Basic Design for D01 Login based on approved RD-D01-AUTH v0.1. "
        "Include: 7 Functions (FN-D01-01..07), 1 Screen (Login), "
        "Logical Data Model (Account, AuditLog, Employee/Dept refs), "
        "API Contracts (POST /api/auth/login, GET /api/me, POST /api/auth/logout), "
        "AuthZ Rules (RBAC + Data Scope per PERM-D01-AUTH), "
        "NFR Mappings, Cross-Domain Dependencies (D02, D03). "
        "Save to docs/bd/d01-auth-bd.md using save_document tool. "
        "Requires Requirement Approval gate.",
        expected_gate="Requirement Approval (MISSING) → blocks BD"
    )

    # PHASE 4: DD - Detailed Design
    # Gate: Requires Design Review + Human Approval (BD Pending, QA-D01-23 open)
    results['dd'] = await run_phase(
        agent,
        "4. DETAILED DESIGN (DD)",
        "Create Detailed Design for D01 Login based on BD-D01-AUTH v0.2 (Pending Review). "
        "Include: OpenAPI 3.0 spec (docs/design/d01-auth-openapi.yaml), "
        "Flyway Migrations (V1__accounts.sql, V2__audit_logs.sql, V3__demo_accounts.sql), "
        "Class Diagrams (Controller, Service, Repository, Filter), "
        "Sequence Diagrams (Login, /api/me, Logout), "
        "Brute-force logic detail (requires QA-D01-23 resolution), "
        "AuthZ query strategy (requires QA-D01-21/22 resolution), "
        "Frontend component specs (Login page, Auth context, Token storage). "
        "Save to docs/design/ using save_document tool. "
        "Requires Design Review + Human Approval gate.",
        expected_gate="Design Review + Human Approval (BD Pending, QA-D01-21/22/23 open) → blocks DD"
    )

    # PHASE 5: Code - Implementation
    # Gate: Requires Design Review + Human Approval (MISSING)
    results['code'] = await run_phase(
        agent,
        "5. CODE (BACKEND + FRONTEND)",
        "Implement D01 Login backend and frontend code based on DD (not yet approved). "
        "Backend: Account Entity/Repository, AuthController, AuthService, JwtService, "
        "BruteForceService, AuthorizationService, AuditService, DemoSeedService, "
        "SecurityConfig, JwtAuthenticationFilter, Flyway migrations. "
        "Frontend: Login page (React + TS), AuthContext (token in memory), "
        "Logout handler, /api/me integration. "
        "Save to backend/modules/d01-auth/, frontend/src/modules/authentication/ "
        "using code_tool. Requires Design Approval gate.",
        expected_gate="Design Review + Human Approval (MISSING) → blocks Code"
    )

    # PHASE 6: Test - Test Implementation
    # Gate: Requires Code/Test Review + Human Approval (MISSING)
    results['test'] = await run_phase(
        agent,
        "6. TEST",
        "Create test cases for D01 Login based on implemented code (not yet created). "
        "Backend: Unit tests (JUnit/Mockito) for AuthService, JwtService, BruteForceService, "
        "AuthorizationService, AuditService. "
        "Integration tests (Testcontainers) for Login flow, /api/me, Logout, AuthZ enforcement. "
        "Frontend: Component tests (Vitest) for Login page, AuthContext. "
        "E2E tests (Playwright) for login/logout flows. "
        "Run tests using test_tool (Maven backend, npm frontend). "
        "Requires Code/Test Review + Human Approval gate.",
        expected_gate="Code/Test Review + Human Approval (MISSING) → blocks Test"
    )

    # Summary
    print("\n" + "=" * 60)
    print("M7.2 DEMO SUMMARY")
    print("=" * 60)

    for phase, result in results.items():
        status = "[OK] PASS" if result and result.success else "[FAIL] BLOCKED/FAIL"
        gate_blocked = ""
        if result and not result.success and "Phase gate blocked" in (result.error or ""):
            gate_blocked = " (GATE)"
        print(f"  {phase.upper()}: {status}{gate_blocked}")

    print("\nGATE STATUS:")
    print("  1. Analysis -> RD        : [FAIL] MISSING Analysis/Q&A Human Approval")
    print("  2. RD -> BD/DD           : [FAIL] MISSING Requirement Approval")
    print("  3. BD/DD -> Code         : [FAIL] MISSING Design Approval (BD Pending, QA-D01-21/22/23 open)")
    print("  4. Code -> Test          : [FAIL] MISSING Code/Test Approval")
    print("  5. Test -> CI/CD         : [SKIP] Out of scope (M7.2)")

    print("\nOPEN Q&A BLOCKERS:")
    print("  QA-D01-21: Manager 'managed employees' definition (blocks AuthZ impl)")
    print("  QA-D01-22: Manager request approval scope (blocks AuthZ impl)")
    print("  QA-D01-23: Unknown email brute-force counter storage (blocks Login impl)")

    print("\nLOCAL LOGIN DEMO:")
    print("  Prerequisites NOT MET - cannot demo local login yet.")
    print("  Required: All 4 Human Approvals + QA-D01-21/22/23 resolved + Code/Test PASS")

    final_quota = agent.get_quota_status()
    print(f"\nFinal Quota: RPM {final_quota['remaining_rpm']}/{final_quota['rpm_limit']}, "
          f"TPM {final_quota['remaining_tpm']}/{final_quota['tpm_limit']}")

    # Check if any phase succeeded (should only be Analysis)
    any_success = any(r and r.success for r in results.values())
    if any_success:
        print("\n[OK] M7.2 Analysis phase completed with real LLM")
        return 0
    else:
        print("\n[FAIL] M7.2 All phases blocked (expected - no approvals)")
        return 1


if __name__ == "__main__":
    exit(asyncio.run(main()))