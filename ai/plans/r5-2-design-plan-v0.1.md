# R5.2 — ADK Workflow + HITL Design Plan

**Status**: PROPOSED — Waiting for Human Approval  
**Scope**: R5.2 only (Workflow & HITL Migration per R4 Phase 2)  
**Baseline**: R5.1 PASS (147/147 tests), R4 ADK Native Architecture, R3 POC Workflow  
**Date**: 2026-12-12 Asia/Tokyo  

---

## 1. Problem Statement (Current State)

| Component | Current Implementation | Issue |
|-----------|----------------------|-------|
| Phase routing | Custom `_get_phase_tools()` + `_check_phase_gate()` in `agent.py` | Imperative, hard to test, no pause/resume |
| Approval gates | `_has_human_approval_evidence()` reads files ad-hoc | Not integrated with workflow state |
| HITL | Manual STOP/continue in `run()` | No native pause/resume, process restart loses state |
| Tools | Phase-scoped but attached imperatively | No declarative tool attachment per workflow node |
| Retry/FIX loops | Custom `_run_with_fix_loop()` | Not declarative, no native retry config |

---

## 2. Target State (R5.2 Acceptance Criteria)

| Metric | Target | Source |
|--------|--------|--------|
| **Workflow orchestration** | ADK `Workflow` graph (Analysis→RD→BD→DD→Code→Test→CI/CD) | R4 Priority 2 |
| **HITL pause** | `FunctionNode` returns `NodeStatus.WAITING` at each approval gate | R3 POC: `await_human_approval` tool |
| **HITL resume** | Same session continues from `check_approval` node | R3 POC: `check_approval_evidence` tool |
| **Fail-closed** | Without approval → `check_approval` returns BLOCKED | MVP Rules Item 3 |
| **No re-run** | Completed phases cached in `ctx.state` | ADK Workflow state persistence |
| **Token efficiency** | Reuse R5.1 trimmed prompt (3,806 chars) + phase-scoped tools | R5.1 baseline |

---

## 3. Implementation Plan (Minimal Changes)

### 3.1 Files to Create/Modify

| File | Change | Rationale |
|------|--------|-----------|
| `agent/workflow/sdlc_workflow.py` | **CREATE** ADK Workflow definition (Analysis→RD→BD→DD→Code→Test→CI/CD) | R4 Priority 2: Replace custom routing |
| `agent/workflow/__init__.py` | **CREATE** Export workflow builder | Module structure |
| `agent/routing/mvp_rules.py` | **MODIFY** Keep approval contract verification (7-field), remove imperative gate logic | Keep governance, replace flow control |
| `agent/core/agent.py` | **MODIFY** Replace `run()` with workflow execution, keep security/quota | Delegate orchestration to ADK Workflow |
| `agent/core/adk_agent.py` | **MODIFY** Add `run_workflow()` method, SQLite session for persistence | Native ADK Workflow runner |
| `agent/tests/test_r5_2_workflow.py` | **CREATE** Mock tests: progression, missing/invalid approval, reject/resume, no re-run | Acceptance criteria |

### 3.2 ADK Workflow Graph

```
START → load_context → draft_analysis → human_approval(requirement) → check_approval(requirement)
    → draft_rd → human_approval(design) → check_approval(design)
    → draft_bd → draft_dd → human_approval(design_final) → check_approval(design_final)
    → draft_code → draft_test → human_approval(code_test) → check_approval(code_test)
    → trigger_ci_cd → analyze_ci_cd → human_approval(deploy) → check_approval(deploy) → END
```

Each `human_approval` node pauses with `NodeStatus.WAITING`. On resume, `check_approval` verifies evidence.

### 3.3 Node Functions (Reuse R3 POC Pattern)

| Node | Function | Input (ctx.state) | Output (ctx.state) | Tools |
|------|----------|-------------------|---------------------|-------|
| `load_context` | `fn_load_context` | task | context, rules, loaded | `load_mvp_context` |
| `draft_analysis` | `fn_draft_analysis` | task, context, rules | analysis_output | `draft_analysis` (LLM) |
| `human_approval(requirement)` | `fn_human_approval` | analysis_output | status=waiting | `await_human_approval` |
| `check_approval(requirement)` | `fn_check_approval` | - | has_approval | `check_approval_evidence` |
| `draft_rd` | `fn_draft_rd` | analysis_output | rd_output | `draft_rd` (LLM) |
| `draft_bd` | `fn_draft_bd` | rd_output | bd_output | `draft_bd` (LLM) |
| `draft_dd` | `fn_draft_dd` | bd_output | dd_output | `draft_dd` (LLM) |
| `human_approval(design_final)` | `fn_human_approval` | dd_output | status=waiting | `await_human_approval` |
| `check_approval(design_final)` | `fn_check_approval` | - | has_approval | `check_approval_evidence` |
| `draft_code` | `fn_draft_code` | dd_output | code_output | `code_tool` |
| `draft_test` | `fn_draft_test` | code_output | test_output | `test_tool` |
| `human_approval(code_test)` | `fn_human_approval` | test_output | status=waiting | `await_human_approval` |
| `check_approval(code_test)` | `fn_check_approval` | - | has_approval | `check_approval_evidence` |
| `trigger_ci_cd` | `fn_trigger_ci` | - | run_id | `ci_cd_tool` |
| `analyze_ci_cd` | `fn_analyze_ci` | run_id | ci_result | `ci_cd_tool` |
| `human_approval(deploy)` | `fn_human_approval` | ci_result | status=waiting | `await_human_approval` |
| `check_approval(deploy)` | `fn_check_approval` | - | has_approval | `check_approval_evidence` |

### 3.4 Reuse R5.1 Components

| R5.1 Component | Reused In |
|----------------|-----------|
| `MVPContextLoader.get_base_instruction()` | LLM agent `instruction` for all drafter nodes |
| `MVPContextLoader.get_dynamic_instruction()` | Per-phase instruction injection |
| `_get_phase_tools()` | Tool attachment per workflow node |
| `_build_prompt()` trimmed (321 chars) | User prompt for LLM nodes |
| `MVPContextLoader.resolve_task_scope()` | `load_context` node task resolution |

---

## 4. Mock Test Strategy (No LLM Required)

### 4.1 Test Cases (Reuse R3 POC `test_poc.py` patterns)

```python
# 1. Full progression with approvals
async def test_workflow_full_progression():
    # Create approvals for all 4 gates
    # Run workflow
    # Assert all phases complete, RD/BD/DD/Code/Test/CI outputs in ctx.state

# 2. Missing approval blocks at gate
async def test_workflow_missing_approval_blocks():
    # No approval file created
    # Run workflow
    # Assert pauses at human_approval, check_approval returns BLOCKED

# 3. Invalid approval (missing field) rejects
async def test_workflow_invalid_approval_rejected():
    # Create approval with missing field
    # Run workflow
    # Assert check_approval returns BLOCKED

# 4. Reject then approve (resume)
async def test_workflow_reject_then_approve():
    # Create REJECT approval
    # Run workflow → blocked
    # Update to APPROVE
    # Resume session → continues from check_approval

# 5. No re-run of completed phases
async def test_workflow_no_rerun_completed():
    # Run workflow with approvals
    # Verify ctx.state has analysis_output, rd_output from first run
    # Resume after Code approval
    # Assert analysis/rd not re-executed (check call counts)
```

### 4.2 Acceptance Tests

- [ ] All existing 147 tests PASS (M3-M7.3 regression)
- [ ] Workflow graph builds without error
- [ ] HITL pause at each gate (WAITING status)
- [ ] Resume continues from check_approval node
- [ ] Missing/invalid approval → BLOCKED (fail-closed)
- [ ] Reject → resume with APPROVE continues
- [ ] Completed phases cached in `ctx.state` (no re-run)
- [ ] SQLite session survives process restart

---

## 5. Rollback Plan (Per R4)

| Trigger | Action | Time |
|---------|--------|------|
| HITL deadlock, resume fails | Revert to `SDLCBaseAgent.run()` phase gates, keep `sdlc_workflow.py` dormant | < 15 min |
| Workflow graph build fails | Disable `run_workflow()`, fall back to imperative `run()` | < 10 min |

---

## 6. Constraints & Non-Goals (Per User Directive)

| Constraint | Status |
|------------|--------|
| No session migration (keep R5.1 session) | Enforced |
| No tools/retry optimization | Enforced |
| No HRM/CI/CD changes | Enforced |
| No R5.3–R5.5 implementation | Explicit — STOP after R5.2 |
| No Real LLM/CI/CD calls | Enforced — mock only |
| Only FIX CORE blockers, rest PENDING | Enforced |
| No audit/refactor outside scope | Enforced |
| Max token savings (reuse R5.1) | Enforced |

---

## 7. Approval

| Field | Value |
|-------|-------|
| Stage / Scope / Version | R5.2 ADK Workflow + HITL / ADK Native / 1.0 |
| Approver | Project Owner |
| Timestamp + Timezone | 2026-12-12 Asia/Tokyo |
| Decision | [ ] APPROVE  [ ] REJECT  [ ] REVISE |
| Review Link | `ai/plans/r5-2-design-plan-v0.1.md` |
| Evidence | R4 ADK Native Architecture, R3 POC Workflow (12 tests), R5.1 PASS (147/147) |
| Exact Version / Scope | R5.2-WORKFLOW-HITL v1.0 |

---

**Next**: Upon approval → Execute R5.2 implementation per plan above.  
**Blocker**: Without approval → R5.2 not initiated, R5.1 baseline continues.