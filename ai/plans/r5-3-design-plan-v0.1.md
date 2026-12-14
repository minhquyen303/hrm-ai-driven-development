# R5.3 — Session & Persistence Design Plan

**Status**: PROPOSED — Waiting for Human Approval  
**Scope**: R5.3 only (Session Persistence per R4 Phase 3)  
**Baseline**: R5.2 PASS (162/162 tests), R4 ADK Native Architecture, R3 POC Persistence  
**Date**: 2026-12-12 Asia/Tokyo  

---

## 1. Problem Statement (Current State)

| Component | Current (R5.2) | Issue |
|-----------|----------------|-------|
| Session storage | InMemorySessionService in workflow, optional SQLite in ADKBoundedExecutor | Dual session sources, no single source of truth |
| Process restart | In-memory sessions lost on restart | Cannot resume workflow after process crash/restart |
| State persistence | `ctx.state` in workflow, ADK session events separate | Two state systems, no unified persistence |
| History limit | `MAX_HISTORY_TURNS = 3` enforced in ADKBoundedExecutor only | Not enforced when using DatabaseSessionService |

---

## 2. Target State (R5.3 Acceptance Criteria)

| Metric | Target | Source |
|--------|--------|--------|
| **Single session store** | ADK `DatabaseSessionService` (SQLite) as sole session/state source | R4 Phase 3 |
| **Process restart survival** | Workflow resume after process restart with same `session_id` | R3 POC: `test_persistence.py` |
| **No dual session** | Remove InMemorySessionService from main flow; keep only for isolated tests | R5.2 rollback strategy |
| **History limit preserved** | `MAX_HISTORY_TURNS = 3` enforced on DB-backed sessions | R5.1 acceptance |
| **No re-run on resume** | Completed phases cached in `ctx.state["phase_outputs"]` survive restart | R5.2: already implemented |
| **Fail-closed gates** | Missing/invalid approval still BLOCKED after restart | MVP Rules Item 3 |

---

## 3. Implementation Plan (Minimal Changes)

### 3.1 Files to Create/Modify

| File | Change | Rationale |
|------|--------|-----------|
| `agent/workflow/sdlc_workflow.py` | **MODIFY** `run_workflow()`/`resume_workflow()` to use `DatabaseSessionService` by default | Single SQLite persistence |
| `agent/core/adk_agent.py` | **MODIFY** Remove InMemory fallback; use DB session consistently | Unified session source |
| `agent/core/agent.py` | **MODIFY** Remove InMemory fallback from `run_workflow()`/`resume_workflow()` | Unified session source |
| `agent/tests/test_r5_3_persistence.py` | **CREATE** Mock tests: pause → restart → resume, no re-run, session isolation, fail-closed gates | Acceptance criteria |

### 3.2 Session Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    DatabaseSessionService                    │
│  SQLite: .adk_sessions.db (workspace_root)                  │
│  Tables: sessions, events, state                            │
└─────────────────────────────────────────────────────────────┘
                              │
          ┌───────────────────┼───────────────────┐
          ▼                   ▼                   ▼
   ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
   │   Workflow  │    │  ADK Agent  │    │   Tests     │
   │  (primary)  │    │ (secondary) │    │ (InMemory)  │
   └─────────────┘    └─────────────┘    └─────────────┘
```

### 3.3 Key Changes

1. **`run_workflow()`**: Default to `DatabaseSessionService` with SQLite at `workspace_root/.adk_sessions.db`
2. **`resume_workflow()`**: Same DB service, looks up existing session by `session_id`
3. **History limit**: Apply `MAX_HISTORY_TURNS = 3` truncation when loading session from DB
4. **Rollback**: Keep `InMemorySessionService` available for isolated unit tests (not main flow)

---

## 4. Mock Test Strategy (No LLM Required)

### 4.1 Test Cases (Reuse R3 POC `test_persistence.py` patterns)

```python
# 1. Pause → process restart → same session resume
async def test_pause_restart_resume():
    # Run workflow to first HITL gate (pauses)
    # Simulate process restart (new runner, same session_id)
    # Resume - should continue from check_approval
    # Verify no re-run of load_context/draft_analysis

# 2. Session isolation
async def test_session_isolation():
    # Two concurrent sessions with different session_ids
    # Each maintains own state, approvals, phase outputs
    # No cross-contamination

# 3. Missing approval still BLOCKED after restart
async def test_missing_approval_blocked_after_restart():
    # Pause at gate, no approval written
    # Restart, resume
    # check_approval returns BLOCKED

# 4. Invalid approval still BLOCKED after restart
async def test_invalid_approval_blocked_after_restart():
    # Pause at gate, write invalid approval (missing fields)
    # Restart, resume
    # check_approval returns BLOCKED

# 5. Valid approval passes after restart
async def test_valid_approval_passes_after_restart():
    # Pause at gate, write valid 7-field approval
    # Restart, resume
    # check_approval returns APPROVED, continues to next phase
```

### 4.2 Acceptance Tests

- [ ] All existing 162 tests PASS (M2.2-M7.3 + R5.2 regression)
- [ ] Workflow pauses at HITL gate, process restart simulated
- [ ] Resume continues from `check_approval` (not `load_context`)
- [ ] Phase outputs preserved in `ctx.state` across restart
- [ ] Session isolation: concurrent sessions don't interfere
- [ ] Missing/invalid approval → BLOCKED after restart
- [ ] Valid approval → continues to next phase
- [ ] History limit (3 turns) enforced on DB sessions

---

## 5. Rollback Plan (Per R4)

| Trigger | Action | Time |
|---------|--------|------|
| DB session corruption/lock | Fall back to `InMemorySessionService` in workflow runner | < 5 min |
| SQLite migration issues | Disable DB session, use R5.2 InMemory flow | < 10 min |

---

## 6. Constraints & Non-Goals (Per User Directive)

| Constraint | Status |
|------------|--------|
| No HRM/CI/CD changes | Enforced |
| No tools/retry optimization | Enforced |
| No R5.4–R5.5 implementation | Explicit — STOP after R5.3 |
| No Real LLM/CI/CD calls | Enforced — mock only |
| Only FIX CORE blockers | Enforced |
| No audit/refactor outside scope | Enforced |
| Max token savings (reuse R5.1/R5.2) | Enforced |

---

## 7. Approval

| Field | Value |
|-------|-------|
| Stage / Scope / Version | R5.3 Session & Persistence / ADK Native / 1.0 |
| Approver | Project Owner |
| Timestamp + Timezone | 2026-12-12 Asia/Tokyo |
| Decision | [ ] APPROVE  [ ] REJECT  [ ] REVISE |
| Review Link | `ai/plans/r5-3-design-plan-v0.1.md` |
| Evidence | R4 ADK Native Architecture Phase 3, R3 POC Persistence (test_persistence.py), R5.2 PASS (162/162) |
| Exact Version / Scope | R5.3-SESSION-PERSISTENCE v1.0 |

---

**Next**: Upon approval → Execute R5.3 implementation per plan above.  
**Blocker**: Without approval → R5.3 not initiated, R5.2 baseline continues.