# M7.3 WP2 — Real CI Integration Plan

| Metadata | Giá trị |
|---|---|
| Document ID | PLAN-M7-3-WP2-REAL-CI |
| Version | 0.1 |
| Status | Draft |
| Parent | `ai/plans/m7-3-design-plan-v0.1.md` |
| Source | M6 CI/CD tool (mock); `.github/workflows/` (ci.yml, build-push.yml, cd.yml) |
| Scope | Extend M6 `ci_cd_tool` mock → real GitHub Actions API; Reuse existing workflows; CD gate verification |
| Constraints | No new CI infrastructure; Reuse M6 structure; Fail-closed gates; No deploy without explicit authorization |

---

## 1. Objective

Extend the M6 mock `ci_cd_tool` to perform **real** GitHub Actions operations:

1. `trigger_ci` — POST workflow_dispatch to GitHub API
2. `check_status` — GET run status (polling)
3. `analyze_result` — GET jobs, parse conclusions, return structured result
4. CD gate — Verify CI + Build&Push success on same SHA before deploy

---

## 2. Reuse Inventory (M6 Assets)

| Asset | Location | Reuse Plan |
|---|---|---|
| `ci_cd_tool.py` | `agent/tools/ci_cd_tool.py` | Extend functions; keep mock fallback for tests |
| Tool registration | `agent/tools/__init__.py` | No change |
| Agent wiring | `agent/core/agent.py` | No change |
| Phase gate | `agent/core/agent.py:_check_phase_gate` | No change (already enforces Code/Test → CI/CD) |
| FIX loop | `agent/core/agent.py:_run_with_fix_loop` | Reuse for CI failures |
| Workflows | `.github/workflows/ci.yml`, `build-push.yml`, `cd.yml` | Trigger via API; no workflow changes needed |
| Tests | `agent/tests/test_m6_workflow.py` | Extend with real-mode mock HTTP |

---

## 3. Implementation Tasks

| # | Task | Details | Effort |
|---|---|---|---|
| 1 | GitHub auth config | Read `GITHUB_TOKEN` or OIDC creds from env; fail-closed if absent | Small |
| 2 | `trigger_ci` real | `POST /repos/{owner}/{repo}/actions/workflows/{id}/dispatches` with `ref` + inputs | Medium |
| 3 | `check_status` real | `GET /repos/{owner}/{repo}/actions/runs/{run_id}` until completed | Medium |
| 4 | `analyze_result` real | `GET .../runs/{run_id}/jobs` → map job conclusions → structured result | Medium |
| 5 | CD gate verification | Query CI and Build&Push runs for same SHA; require both `success` | Medium |
| 6 | Artifact check | Verify workflow artifacts exist (optional, graceful degrade) | Small |
| 7 | E2E test (mocked HTTP) | Extend `test_m6_workflow.py` with `httpx` MockTransport | Medium |
| 8 | Config toggle | `CI_CD_MODE=mock\|real` env; default mock for test isolation | Small |

---

## 4. API Contract

| Operation | Method | Endpoint | Returns |
|---|---|---|---|
| Trigger | POST | `/repos/{o}/{r}/actions/workflows/{wf}/dispatches` | 204 + run lookup by SHA |
| Status | GET | `/repos/{o}/{r}/actions/runs/{run_id}` | `status`, `conclusion` |
| Analyze | GET | `/repos/{o}/{r}/actions/runs/{run_id}/jobs` | Job list with conclusions |
| CD Gate | GET | `/repos/{o}/{r}/actions/runs?head_sha={sha}` | Filter CI + Build&Push success |

---

## 5. Gates & Blockers

| Gate | Requirement | Status |
|---|---|---|
| Code/Test Approval | `ai/approvals/code-test-d01-auth-v1.0.md` APPROVE | ❌ **BLOCKER** |
| GitHub credentials | OIDC role or PAT in env | ❌ **BLOCKER** |
| Real CI authorization | Explicit human instruction | ❌ **BLOCKER** |
| CD deploy authorization | Explicit human instruction (separate) | ❌ **BLOCKER** |

**Fail-closed**: `_check_phase_gate` blocks CI/CD tasks without Code/Test Approval. Real mode requires credentials; absent → error, never silent mock success.

---

## 6. Security Gate (Public Deploy)

| Requirement | Status | Blocks |
|---|---|---|
| Bucket4j rate limiting (NFR-D01-07) | ❌ Not implemented | Public deploy |
| HTTPS/TLS | ❌ Local only | Public deploy |
| AWS Secrets Manager | ❌ Local .env | Public deploy |

**WP2 scope is CI integration only** — deployment remains blocked until security requirements met. Internal/demo CI runs OK.

---

## 7. Non-Goals

- ❌ AWS/EC2 provisioning or deployment execution
- ❌ Workflow YAML changes (trigger existing workflows as-is)
- ❌ Bucket4j implementation (separate work package)
- ❌ Commit/merge without authorization

---

## 8. Traceability

| Plan Item | MVP Standard | Asset |
|---|---|---|
| §2 Reuse | workflow.md CI/CD row | M6 plan `ai/plans/m6-design-plan-v0.1.md` |
| §3 Tasks | review.md Code/Test → CI/CD gate | `ci_cd_tool.py` mock structure |
| §5 Gates | review.md all gates | `_has_human_approval_evidence` |
| §6 Security | NFR-D01-07, NFR-D01-08 | DD-D01-AUTH-SEC |
