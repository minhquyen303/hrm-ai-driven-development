# M6 Minimum Design Plan — CI/CD Agent MVP

| Metadata | Giá trị |
|---|---|
| Document ID | PLAN-M6-CICD-AGENT |
| Version | 0.1 |
| Status | Draft |
| Source | MVP Standard workflow.md (CI/CD row) + review.md (Code/Test → CI/CD gate, Release/deployment gate); Existing `.github/workflows/` (ci.yml, build-push.yml, cd.yml) |
| Scope | CI/CD Agent tooling + workflow integration; GitHub Actions trigger/status/result analysis; CD gate verification |
| Constraints | Demo First; reuse existing GitHub Actions and Agent Tools (M3/M4); Mock-based smoke test; No real CI/CD trigger or deployment in M6 |

---

## 1. Objective

Implement the CI/CD phase of the SDLC Agent workflow so that an Agent can:

1. Verify the Code/Test gate has passed (Code/Test Review + Human Approval).
2. Trigger a GitHub Actions CI run (mock in M6 demo; real API integration deferred).
3. Poll workflow status.
4. Analyze CI results (pass/fail per job).
5. Verify the CD gate before allowing deployment hand-off.

This plan reuses:
- **Phase gate mechanism** (`_check_phase_gate`) from M3/M4 for Code/Test → CI/CD gate.
- **Human Approval Contract** (`_has_human_approval_evidence`) from M3.
- **FIX loop** (`_run_with_fix_loop`) pattern for CI failure retries (bounded).
- **Tool registration** pattern from M4 (`code_tool`, `test_tool`).

---

## 2. Workflow Stages (MVP Standard)

Per [`workflow.md`](../mvp-standard/workflow.md) CI/CD row:

> **CI/CD**: approved Code/Test/build and deployment design/runbook | Local Compose verification; permitted pipeline checks; prepare release/migration/backup/tested rollback and environment readiness | Security/manual staging/production gates retained; explicit scoped deployment instruction required. Design approval/green CI does not authorize deployment. Record smoke/monitoring/release and review results.

Per [`review.md`](../mvp-standard/review.md) gates:

| Gate | Minimum evidence / exit |
|---|---|
| **Code/Test → CI/CD** | Actual build/revision/environment/results, integration/E2E/security and coverage; no required failed/skipped/unverified checks. **Result review PASS + Human Code/Test Approval before CI/CD handoff.** |
| **Release/deployment** | Local Compose, approved build/Code/Test/design/runbook/environment, migration/backup/tested rollback, least privilege/secrets, scans and manual approvals; **explicit deployment authorization**. Post-deploy smoke/monitoring/release evidence and review. |

---

## 3. Existing GitHub Actions Pipelines

| Workflow | File | Trigger | Jobs | Purpose |
|---|---|---|---|---|
| HRM CI | `.github/workflows/ci.yml` | push to `main`/`chore/setup-ci`, PR to `main` | Frontend CI (lint/build/test), Backend CI (Maven verify + integration), Docker CI (compose build) | Quality gate |
| Build & Push | `.github/workflows/build-push.yml` | push to `main`, workflow_dispatch | Build & Push Docker images to ECR (OIDC) | Artifact registry |
| CD Deploy Demo | `.github/workflows/cd.yml` | workflow_run completed (HRM CI + Build & Push) on `main` | Validate triggers, verify ECR images, deploy to EC2 via SSM, health check | Deployment |

**CD trigger chain**: CI success + Build & Push success on same SHA → CD validates both → deploys.

---

## 4. CI/CD Tool Design

### 4.1 New Tool: `ci_cd_tool`

A new ADK FunctionTool for CI/CD operations with three actions:

| Action | Input | Output | Mock Behavior (M6) | Real Behavior (Future) |
|---|---|---|---|---|
| `trigger_ci` | branch, workflow_id (optional) | run_id, status, workflow_url | Returns synthetic run_id + status "queued" | POST to GitHub Actions API |
| `check_status` | run_id | status (queued/in_progress/completed), conclusion (success/failure/skipped) | Returns configurable mock status sequence | GET run status from GitHub API |
| `analyze_result` | run_id | Per-job results, overall pass/fail, failed job names | Parses mock result data | Fetch job details from GitHub API |

**Constraints**:
- Mock mode by default (`mock_ci: true` in config).
- No real API calls in M6 tests (offline).
- Workspace boundary: tool operates on workflow metadata only, no file writes.
- Timeout-bounded polling.

### 4.2 Tool Registration

Register `ci_cd_tool` in `agent/tools/__init__.py` following M4 pattern:

```python
from .ci_cd_tool import ci_cd_trigger, ci_cd_status, ci_cd_analyze
# Register as FunctionTools in get_all_tools()
```

### 4.3 Agent Integration

Add `ci_cd_tool` (the three functions, or a unified tool) to `HRMAgent.available_tools` so the LLM can invoke CI/CD operations after the Code/Test gate passes.

---

## 5. CD Gate Verification

The existing `_check_phase_gate()` already enforces:

- Task containing "deploy"/"pipeline"/"ci"/"cd" keywords → requires `code_test` gate → `_has_human_approval_evidence(gate_type="code_test", ...)`.

M6 extends verification:

| Check | Mechanism |
|---|---|
| Code/Test approval exists | `_has_human_approval_evidence` with scope keywords: `code`, `test`, `code/test` |
| CI result available | `ci_cd_analyze` returns conclusion=success |
| Build artifact exists | Mock: `analyze_result` includes `artifact_present: true` |
| Deployment authorization | Explicit flag in task prompt (human instruction) — separate from approval file |

**Fail-closed**: Any missing evidence → blocked with descriptive error.

---

## 6. Workflow Progression (M6 Demo Scenario)

```
1. Developer completes Code + Test phases (M4/M5 PASS'd)
2. Code/Test Review PASS + Human Approval recorded in ai/approvals/
3. Agent task: "Run CI pipeline and prepare deployment"
   → _check_phase_gate(): code_test gate → PASS (approval verified)
   → Agent invokes ci_cd_trigger(branch="main") → run_id (mock)
   → Agent invokes ci_cd_status(run_id) → polls until completed
   → Agent invokes ci_cd_analyze(run_id) → conclusion=success, all jobs PASS
   → Agent reports: "CI PASS. CD gate ready. Awaiting explicit deployment authorization."
4. (Deployment NOT executed in M6 — explicit authorization required per Standard)
```

### Failure Scenario

```
1. CI run completes with failure (backend job)
2. Agent analyzes result → conclusion=failure, failed_jobs=["Backend CI"]
3. FIX loop triggers (bounded, max_fix_loops) → Agent fixes code → re-trigger CI
4. If failures persist after max loops → escalate, report FAIL with evidence
```

---

## 7. E2E Smoke Test Scenarios

| ID | Scenario | Expected |
|---|---|---|
| H1 | CI/CD task without Code/Test approval → blocked | Gate rejection |
| H2 | CI/CD task with Code/Test approval → allowed | Gate PASS |
| H3 | Mock CI trigger returns run_id | Tool returns structured result |
| H4 | Mock CI status polling reaches completed/success | Status sequence works |
| H5 | Mock CI analyze returns per-job PASS | All jobs reported |
| H6 | Mock CI analyze returns Backend CI FAIL | Failed job identified |
| H7 | CD gate: CI success + approval → ready | Gate PASS |
| H8 | CD gate: CI failure → blocked | Gate rejection |
| H9 | Full workflow: trigger → status → analyze (mock success) | End-to-end PASS |
| H10 | FIX loop on CI failure → retry → success (mock) | Bounded retry works |

All tests use **mock data** (no network, no real GitHub API).

---

## 8. Implementation Tasks

| # | Task | File(s) | Status |
|---|---|---|---|
| 1 | This Minimum Design Plan | `ai/plans/m6-design-plan-v0.1.md` | ✅ This file |
| 2 | CI/CD tool (trigger/status/analyze, mock mode) | `agent/tools/ci_cd_tool.py` | ⏳ |
| 3 | Register tool in registry | `agent/tools/__init__.py` | ⏳ |
| 4 | Wire into Agent tool list | `agent/core/agent.py` | ⏳ |
| 5 | E2E smoke tests (mock) | `agent/tests/test_m6_workflow.py` | ⏳ |
| 6 | Run M6 tests + M3/M4/M5 regression | — | ⏳ |
| 7 | Update project-status.md | `ai/context/project-status.md` | ⏳ |

---

## 9. Traceability

| Plan Section | MVP Standard | Existing Asset |
|---|---|---|
| §2 CI/CD row | workflow.md line 26 | — |
| §2 Code/Test → CI/CD gate | review.md line 35 | `_check_phase_gate` (M4) |
| §2 Release/deployment gate | review.md line 36 | cd.yml manual auth |
| §3 Pipelines | — | `.github/workflows/*.yml` |
| §4 Tool design | workflow.md "permitted pipeline checks" | M4 tool pattern |
| §5 CD gate | review.md line 35-36 | `_has_human_approval_evidence` (M3) |
| §6 Workflow | workflow.md line 16 chain | M5 Login workflow |
| §7 Tests | review.md "no required failed checks" | M3/M4/M5 test pattern |

---

## 10. Non-Goals (M6)

- ❌ Real GitHub API integration (deferred; mock only)
- ❌ Real deployment execution (explicit authorization gate retained)
- ❌ AWS/EC2 operations
- ❌ Pipeline modification (existing workflows unchanged)
- ❌ Commit/merge/push
