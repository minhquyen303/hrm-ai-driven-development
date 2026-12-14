# R5.5 Design Plan — Retry & Quota Optimization

**Status**: Draft
**Date**: 2026-12-12 Asia/Tokyo
**Owner**: Project Owner
**Prerequisite**: R5.4 COMPLETE (189 tests PASS)

---

## 1. Acceptance Criteria

| # | Criterion | Target |
|---|-----------|--------|
| 1 | Remove multiplicative (exponential) retry delay | Constant delay or ADK native |
| 2 | Shared retry budget across task + FIX loop | Single `max_total_retries` budget |
| 3 | No retry on approval/security/quota errors | Fail-fast for non-recoverable |
| 4 | Free Tier quota tracking preserved | RPM/TPM limits enforced |
| 5 | Token tracking preserved | Per-call + cumulative usage |
| 6 | Mock tests: retry limit, quota exhaustion, recoverable/non-recoverable | 100% PASS |
| 7 | Regression: R5.1–R5.4 tests still PASS | 189+ tests PASS |

---

## 2. Current State (Pre-R5.5)

### Retry Architecture (Nested)
```
Agent.run() → _run_with_fix_loop (max_fix_loops=3)
    → executor.execute() (max_retries=3, exponential backoff 2^attempt)
```
**Total possible calls**: (3+1) × (3+1) = 16 calls worst case

### Quota Tracking
- `QuotaTracker` in `execution.py` — tracks RPM (15) + TPM (250,000)
- Checked in `executor.execute()` before each attempt
- `ADKBoundedExecutor` records usage in `_before_model` / `_after_model`

### Error Classification (Current)
- `QUOTA_EXCEEDED` — stops immediately (no retry)
- `TimeoutError` — stops immediately (no retry)
- Other errors — retried with exponential backoff

---

## 3. Target State (Post-R5.5)

### Shared Retry Budget
- Single config: `max_total_retries = 5` (replaces `max_retries=3` + `max_fix_loops=3`)
- FIX loop consumes from same budget
- No nested retry loops

### Constant Delay
- Replace `base_delay * (2 ** attempt)` with `base_delay_seconds` (constant)
- Or use ADK native retry if available

### Error Classification (Enhanced)
| Category | Errors | Retry? |
|---|---|---|
| **Non-recoverable** | Quota exceeded, Approval gate blocked, Security violation, Scope violation, Invalid tool | **NO** — fail fast |
| **Recoverable** | Transient network, 503, temporary model unavailability | **YES** — constant delay |
| **Fixable** | Build/test/lint failures (FIX loop) | **YES** — consumes from shared budget |

---

## 4. Implementation Plan

### 4.1 Config Changes (`agent/config/agent.yaml`)
```yaml
execution:
  # Replace: max_retries: 3, base_delay_seconds: 2, max_fix_loops: 3
  max_total_retries: 5          # Shared budget for task + FIX loop
  base_delay_seconds: 2         # Constant delay (no exponential)
  max_tokens_per_call: 4000
  quota_rpm: 15
  quota_tpm: 250000
```

### 4.2 ExecutionConfig (`agent/core/config.py`)
- Remove `max_retries`, `base_delay_seconds`, `max_fix_loops`
- Add `max_total_retries`, `base_delay_seconds` (constant)

### 4.3 QuotaTracker Enhancement (`agent/core/execution.py`)
- Add `record_retry()` to track retry consumption
- Add `can_retry()` check combining quota + retry budget

### 4.4 ADKBoundedExecutor.execute() (`agent/core/adk_agent.py`)
- Remove multiplicative backoff (`2 ** attempt`)
- Use constant `base_delay_seconds`
- Check retry budget before each attempt
- Fail-fast on non-recoverable errors (quota, approval, security)

### 4.5 SDLCBaseAgent._run_with_fix_loop() (`agent/core/agent.py`)
- Remove separate `max_fix_loops` loop
- Integrate FIX attempts into shared retry budget
- Each FIX attempt = 1 retry from budget
- Track remaining budget across task + FIX

### 4.6 Error Classification Helper
- New method: `_is_recoverable_error(error)` — returns True for transient
- New method: `_is_non_recoverable_error(error)` — returns True for quota/approval/security
- Reuse `_is_fixable_error()` for FIX loop eligibility

---

## 5. Files to Modify

| File | Change |
|---|---|
| `ai/plans/r5-5-design-plan-v0.1.md` | Created |
| `agent/config/agent.yaml` | Replace retry/fix_loop config |
| `agent/core/config.py` | Update ExecutionConfig dataclass |
| `agent/core/execution.py` | Enhance QuotaTracker with retry budget |
| `agent/core/adk_agent.py` | Remove exponential backoff, add retry budget check, fail-fast non-recoverable |
| `agent/core/agent.py` | Merge FIX loop into shared retry budget |
| `agent/tests/test_r5_5_retry.py` | New mock tests (retry limit, quota exhaustion, error classification) |

---

## 6. Rollback Strategy

If R5.5 breaks tests:
1. Revert `agent/config/agent.yaml` to `max_retries: 3`, `max_fix_loops: 3`
2. Revert `agent/core/config.py` ExecutionConfig
3. Revert `agent/core/execution.py` QuotaTracker changes
4. Revert `agent/core/adk_agent.py` execute() retry logic
5. Revert `agent/core/agent.py` _run_with_fix_loop()
6. Delete `agent/tests/test_r5_5_retry.py`
7. All R5.1–R5.4 tests must still PASS

---

## 7. Constraints

- ✅ No HRM/CI/CD changes
- ✅ No new frameworks
- ✅ Only FIX CORE blockers
- ✅ Mock tests only (no Real LLM/CI/CD)
- ✅ Preserve R5.1–R5.4 optimization gains (3,806 chars, 43% tool reduction, persistence)
- ✅ STOP after R5.5

---

## 8. Test Scenarios (Mock)

| Test | Description |
|---|---|
| `test_retry_budget_exhausted` | 5 retries consumed → MAX_RETRIES |
| `test_quota_exceeded_no_retry` | Quota hit → immediate QUOTA_EXCEEDED |
| `test_approval_blocked_no_retry` | Gate blocked → immediate ERROR |
| `test_security_violation_no_retry` | Path outside allowed_dirs → immediate ERROR |
| `test_transient_error_retry` | 503 → retried with constant delay |
| `test_fix_loop_consumes_budget` | Each FIX attempt reduces remaining budget |
| `test_shared_budget_task_then_fix` | Task retries + FIX retries ≤ max_total_retries |
| `test_constant_delay_not_exponential` | Delay = base_delay_seconds (not 2^attempt) |

---

## 9. Token Savings Target

- No direct token reduction in R5.5
- Indirect: fewer wasted retries on non-recoverable errors → fewer API calls
- Preserves R5.1 3,806 chars/call budget