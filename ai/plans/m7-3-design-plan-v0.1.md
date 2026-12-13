# M7.3 Minimum Design Plan — Real CI/CD Preparation

| Metadata | Giá trị |
|---|---|
| Document ID | PLAN-M7-3-CICD-PREP |
| Version | 0.1 |
| Status | Draft |
| Source | M7.2 test results; M6 CI/CD Agent MVP; Existing `.github/workflows/`; MVP Standard workflow.md (CI/CD row) |
| Scope | Real CI/CD integration preparation; Identify missing pieces; Code/Test Approval gate verification; Browser verification; Security gate for public deploy |
| Constraints | Demo First; reuse existing GitHub Actions and Agent Tools (M6); Only FIX CORE blockers; PENDING items documented; No commit/merge/deploy without approval |

---

## 1. M7.2 Status Summary

**All CORE backend/authentication tests PASS:**

| Area | Status | Evidence |
|---|---|---|
| **Backend CORE Login/Logout** | ✅ PASS | 200 OK, JWT with `token_version`, RFC 7807 errors, 423 lockout |
| **Frontend→Backend Proxy** | ✅ PASS | Vite (3000) → Spring Boot (8080) → PostgreSQL verified |
| **Flyway Migrations (V1-V4)** | ✅ PASS | Applied to local `hrm-postgres:5432` |
| **CORE Fixes (C-06, C-07, C-08)** | ✅ Verified | `token_version` increment on logout, filter validation, separate `@Version` column |
| **Manager Default Deny** | ✅ PASS | `AuthorizationService` returns `false` for MANAGER |
| **QA-D01-23 Option A** | ✅ Verified | Unknown email: log only, no counter |

**Gate Status (Post-M7.2):**

| Gate | Required Approval | Status | Blocker |
|---|---|---|---|
| Analysis → RD | Analysis/Q&A Human Approval | ✅ **APPROVED** | `ai/approvals/analysis.md` (2026-12-12) |
| RD → BD/DD | Requirement Approval (RD) | ✅ **APPROVED** | `ai/approvals/requirement.md` (2026-12-06) |
| BD → DD | BD Independent Review + Human Approval | ✅ **APPROVED** | `ai/approvals/bd-d01-auth-v0.2.md` (2026-12-12) |
| DD → Code | Design Review + Human Approval (BD+DD) | ✅ **APPROVED** | `ai/approvals/dd-d01-auth-v1.0.md` (2026-12-12) |
| **Code → Test** | **Code/Test Review + Human Approval** | ⚠️ **NEED_HUMAN** | **Code tested, all CORE flows PASS. Requires Human Code/Test Approval.** |
| Test → CI/CD | CI/CD Review + Human Approval | ❌ Missing | Requires Code/Test Approval first |

**DD Human Approval verified** (7-field contract, APPROVE, Project Owner, 2026-12-12 Asia/Tokyo, review link, exact scope).

---

## 2. Objective

Prepare for **real CI/CD execution** by:

1. **Browser verification** of Login/Logout flows (manual end-to-end check)
2. **Code/Test Approval creation** matching current source (required before CI/CD)
3. **Identify gaps** between M6 mock CI/CD tool and real GitHub Actions execution
4. **Security gate check** — block public deploy if security requirements unmet
4. **Create M7.3 Minimum Design Plan** for real CI/CD integration

---

## 3. Real CI/CD Integration Gap Analysis

### 3.1 Current State (M6 Mock)

| Component | Status | Notes |
|---|---|---|
| `ci_cd_tool` | ✅ Implemented | Mock mode only (`trigger`, `status`, `analyze`) |
| Tool registration | ✅ Registered | `agent/tools/__init__.py` |
| Agent integration | ✅ Wired | `HRMAgent.available_tools` |
| Phase gate enforcement | ✅ Active | Code/Test → CI/CD gate via `_check_phase_gate` |
| Human Approval Contract | ✅ Verified | `_has_human_approval_evidence(gate_type="code_test")` |
| FIX loop | ✅ Implemented | Bounded retry on CI failure |

### 3.2 Missing for Real CI/CD Execution

| Gap | Current | Required | Effort |
|---|---|---|---|
| **GitHub API Authentication** | Mock only | Real `GITHUB_TOKEN` or App credentials via OIDC | Medium |
| **Real `trigger_ci`** | Returns mock `run_id` | POST `/repos/{owner}/{repo}/actions/workflows/{workflow_id}/dispatches` | Medium |
| **Real `check_status`** | Simulated polling | GET `/repos/{owner}/{repo}/actions/runs/{run_id}` | Medium |
| **Real `analyze_result`** | Mock job data | GET `/repos/{owner}/{repo}/actions/runs/{run_id}/jobs` + parse conclusions | Medium |
| **Artifact verification** | Mock `artifact_present: true` | Download & verify build artifacts (JAR, Docker images) | Medium |
| **CD gate integration** | Mock check | Real verification of CI success + Build&Push success on same SHA | Medium |
| **AWS/EC2 deployment** | Not implemented | Real SSM commands, ECR verification, health checks | High |

### 3.3 Existing GitHub Actions Workflows (Ready)

| Workflow | File | Trigger | Purpose |
|---|---|---|---|
| **HRM CI** | `.github/workflows/ci.yml` | push/PR to `main` | Frontend (lint/build/test), Backend (Maven verify + integration + Postgres), Docker Compose build |
| **Build & Push** | `.github/workflows/build-push.yml` | push to `main`, manual | Build & Push Docker images to ECR via OIDC |
| **CD Deploy Demo** | `.github/workflows/cd.yml` | workflow_run (CI + Build&Push success on same SHA) | Validate triggers, verify ECR images, deploy to EC2 via SSM, health check |

**CD trigger chain**: CI success + Build & Push success on same SHA → CD validates both → deploys.

---

## 4. Browser Verification Checklist (Manual)

| Test | Steps | Expected |
|---|---|---|
| **Login Success** | Open `http://localhost:3000` → `/login` → Enter `admin@demo` / `AdminPass123!` → Submit | Redirect to protected route; token stored in memory; auth context updated |
| **Login Failure (Wrong Password)** | Same → Enter wrong password → Submit | Inline error "Invalid email or password"; stays on `/login` |
| **Login Failure (Unknown Email)** | Same → Enter `unknown@demo` / `ValidPass123!` → Submit | Same generic 401 error; no enumeration signal |
| **Protected Route Access** | After login → Navigate to `/dashboard` (or any protected route) | Page loads; user info displayed from `/api/auth/me` |
| **Auto-login on Refresh** | F5 reload → Page | Token persisted in memory; `/api/auth/me` called; user restored |
| **Logout** | Click "Logout" button → Confirm | Token cleared; redirect to `/login`; `/api/auth/me` returns 401 |
| **Stale Token Rejection** | Login → Copy token → Logout → Use stale token in DevTools → Call `/api/auth/me` | 401 response (filter rejects `token_version` mismatch) |

---

## 5. Code/Test Approval Requirement

**Must create** `ai/approvals/code-test-d01-auth-v1.0.md` with 7-field contract:

| Field | Value |
|---|---|
| Stage/Scope/Version | Code/Test Review + Human Approval — Code-D01-AUTH v1.0 (Login MVP unblocked scope) |
| Approver | Project Owner (minhquyen3031994) |
| Timestamp + Timezone | 2026-12-12 Asia/Tokyo (or actual) |
| Decision | **APPROVE** |
| Review Link | `ai/reviews/code-test-d01-auth-review.md` (to be created) |
| Evidence | Code review PASS (CORE only), build PASS, M7.2 test evidence |
| Exact Version/Scope | Backend 19 files + Frontend 3 components, matching DD-D01-AUTH v1.0 unblocked scope |

**Scope**: Only Login MVP unblocked scope (Admin/Employee). Manager AuthZ BLOCKED per QA-D01-21/22.

---

## 6. Security Gate — Public Deploy Blockers

| Requirement | Current Status | Blocks Public Deploy? |
|---|---|---|
| **Bucket4j Rate Limiting** (`/api/auth/login`) | ❌ Not implemented | ⚠️ **YES** — NFR-D01-07 requires rate limiting |
| **Anti-enumeration** (same 401 for unknown/wrong) | ✅ Acceptable for demo (same response) | ⚠️ **Conditional** — If security requirement mandates, blocks deploy |
| **HTTPS/TLS** | ❌ Local only (HTTP) | ⚠️ **YES** — Production requires TLS |
| **Secrets Management** | ✅ Local `.env`, AWS Secrets Manager planned | ⚠️ **Conditional** — Must use AWS Secrets Manager in prod |
| **CORS** | ✅ Configured for `http://localhost:3000` | ⚠️ **Conditional** — Must restrict to production domain |
| **Security Headers** | ✅ Basic (X-Content-Type-Options, etc.) | ⚠️ **Conditional** — CSP, HSTS needed for prod |

**Decision**: Rate limiting (Bucket4j) is a **CORE blocker for public deploy**. Add to M7.3 or M8 scope.

---

## 7. M7.3 Implementation Plan

| # | Task | Owner | Dependency | Status |
|---|---|---|---|---|
| 1 | Browser verification (manual) | User | Frontend running | ⏳ Pending |
| 2 | Create Code/Test Review document | AI | M7.2 test evidence | ⏳ Pending |
| 3 | Create Code/Test Human Approval record | User | Code/Test Review PASS | ⏳ Pending |
| 4 | Add Bucket4j rate limiting to backend | AI | Code/Test Approval | ⏳ Planned (M8) |
| 5 | Extend `ci_cd_tool` for real GitHub API | AI | Code/Test Approval + GitHub credentials | ⏳ Planned |
| 6 | Implement real `trigger_ci` (OIDC or PAT) | AI | GitHub App/OIDC setup | ⏳ Planned |
| 7 | Implement real `check_status`/`analyze_result` | AI | GitHub API access | ⏳ Planned |
| 8 | CD gate: Real CI result verification | AI | Real CI execution | ⏳ Planned |
| 9 | Deployment authorization gate | User | Explicit instruction required | ⏳ Planned |
| 10 | Update project-status.md | AI | All above | ⏳ Pending |

---

## 8. Approval Gates Required Before Real CI/CD

| Gate | Approval File | Status | Required For |
|---|---|---|---|
| **Code/Test Review** | `ai/approvals/code-test-d01-auth-v1.0.md` | ❌ **MISSING** | CI/CD trigger |
| **Code/Test Human Approval** | Same file (7-field contract) | ❌ **MISSING** | CI/CD trigger |
| **CI/CD Review** | `ai/approvals/ci-cd-d01-auth-v1.0.md` | ❌ Missing | Deployment |
| **CI/CD Human Approval** | Same file | ❌ Missing | Deployment |
| **Deployment Authorization** | Explicit human instruction in task | ❌ Missing | `cd.yml` execution |

**Fail-closed**: Any missing gate → blocked at Agent level via `_check_phase_gate()`.

---

## 9. Traceability

| Plan Section | MVP Standard | Existing Asset |
|---|---|---|
| §1 M7.2 Status | workflow.md | M7.2 test evidence |
| §3 Gap Analysis | workflow.md "permitted pipeline checks" | M6 `ci_cd_tool` mock |
| §4 Browser Verification | review.md "no required failed checks" | Frontend LoginPage spec |
| §5 Code/Test Approval | review.md Code/Test → CI/CD gate | DD Approval pattern |
| §6 Security Gate | NFR-D01-07, NFR-D01-08 | DD-D01-AUTH-SEC |
| §7 Implementation | workflow.md CI/CD row | M6 plan + GitHub Actions |
| §8 Gates | review.md all gates | M3/M4/M5/M6 gate pattern |

---

## 10. Non-Goals (M7.3)

- ❌ Real CI/CD trigger or deployment execution
- ❌ AWS/EC2 provisioning
- ❌ Bucket4j implementation (deferred to M8)
- ❌ Commit/merge/push
- ❌ Audit/refactor of M0-M7.2

---

## 11. Output Required Before Proceeding

1. **Browser verification result** (PASS/BLOCKED + evidence)
2. **Code/Test Approval record** created with 7-field contract
3. **M7.3 Plan acknowledged** — gaps identified, security blockers documented
4. **Explicit go/no-go** for M8 (Real CI/CD Integration + Rate Limiting)

**STOP at Code/Test Approval Gate** — no CI/CD execution without Human Code/Test Approval.