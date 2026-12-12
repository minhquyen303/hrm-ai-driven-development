# Code/Test Approval — D01 Authentication

| Field | Value |
|---|---|
| Document ID | APPR-CODE-TEST-D01-AUTH-v1.0 |
| Version | 1.0 |
| Status | **PENDING_HUMAN_APPROVAL** |

---

## 1. 7-Field Human Approval Contract

| Field | Value |
|---|---|
| **Stage/Scope/Version** | Code/Test Review + Human Approval — Code-D01-AUTH v1.0 (Login MVP unblocked scope, matching DD-D01-AUTH v1.0) |
| **Approver** | _To be filled by Project Owner_ |
| **Timestamp + Timezone** | _To be filled (Asia/Tokyo)_ |
| **Decision** | _PENDING — Human to confirm APPROVE_ |
| **Review Link** | `ai/reviews/code-test-d01-auth-review.md` |
| **Evidence** | Code review PASS (CORE only), Backend `mvn compile` PASS, Frontend `npm run build` PASS, M7.2 test evidence (API + Browser PASS) |
| **Exact Version/Scope** | Git HEAD `5e671d25846c6fe1e75c1e5aab79db5825bfe597` on `feature/agent-sdlc-design`: Backend 19 auth files + SecurityConfiguration + application.yml + Flyway V1-V4; Frontend 3 components (TokenStorage, AuthContext, LoginPage) + RequireAuth + router. Login MVP unblocked scope (Admin/Employee). Manager AuthZ BLOCKED per QA-D01-21/22 (default deny). |

---

## 2. Tested Source Revision

| Item | Value |
|---|---|
| Git HEAD | `5e671d25846c6fe1e75c1e5aab79db5825bfe597` |
| Branch | `feature/agent-sdlc-design` |
| Backend | Spring Boot 3.5.16, Java 21, PostgreSQL 16 (Flyway V1-V4) |
| Frontend | Vite 8.4.1, React 19, MUI 9.6.0, axios 1.22.0 |

### Modified Files (tracked, 13)
- `agent/config/agent.yaml`, `agent/core/agent.py`, `agent/core/config.py`, `agent/tools/__init__.py`
- `ai/context/project-status.md`
- `backend/pom.xml`, `backend/src/main/java/com/hrm/config/SecurityConfiguration.java`, `backend/src/main/resources/application.yml`
- `docs/bd/d01-auth-bd.md`, `docs/qa/d01-auth-bd-questions.md`
- `frontend/package.json`, `frontend/package-lock.json`, `frontend/src/app/router.tsx`

### New Files (untracked CODE, D01 Login MVP)
- Backend: `authentication/controller/` (AuthController), `dto/` (LoginRequest, LoginResponse, AccountInfo, AccountResponse, ErrorResponse), `entity/` (AccountEntity, AuditLogEntity), `exception/` (11 files: HrmException + 10 subtypes), `filter/` (JwtAuthenticationFilter), `repository/` (AccountRepository, AuditLogRepository), `service/` (AuthService, JwtService, BruteForceService, AuditService, AuthorizationService, DemoSeedService)
- Migrations: `db/migration/d01/V1__create_accounts_table.sql`, V2, V3, V4
- Frontend: `modules/authentication/components/LoginPage.tsx`, `context/AuthContext.tsx`, `services/tokenStorage.ts`

---

## 3. Test Evidence Summary

| Area | Result | Evidence |
|---|---|---|
| Backend Health | ✅ PASS | `GET /api/health` → `{"status":"UP"}` |
| Login Success | ✅ PASS | 200, JWT with `token_version`, RFC 7807 |
| Login Failure | ✅ PASS | 401, `BadCredentialsException` |
| Unknown Email | ✅ PASS | 401, no counter (QA-D01-23 Option A) |
| Brute-force Lockout | ✅ PASS | 5 attempts → locked; 6th → 423 |
| Logout | ✅ PASS | `token_version` incremented; stale rejected |
| /me Valid/Stale | ✅ PASS | 200 valid / 401 stale |
| Unauthorized | ✅ PASS | 401 without token |
| Manager Default Deny | ✅ PASS | `AuthorizationService` → `false` |
| Frontend Proxy | ✅ PASS | Vite (5173) → Backend (8080) → DB |
| Browser Test | ✅ PASS | Human confirmed 2026-12-12 |

---

## 4. Approval Decision

**Status: PENDING_HUMAN_APPROVAL**

This record is prepared with the exact tested revision and evidence. The APPROVE decision is stored ONLY when the Project Owner provides explicit confirmation with timestamp. Browser Test PASS alone does not constitute Code/Test Approval per MVP Standard.

**To approve**: Fill Approver, Timestamp+Timezone, and Decision=APPROVE in §1, then create `ai/reviews/code-test-d01-auth-review.md` and update Status to APPROVED.

---

## 5. Traceability

| Item | Source |
|---|---|
| DD Approval | `ai/approvals/dd-d01-auth-v1.0.md` (APPROVED 2026-12-12) |
| BD Approval | `ai/approvals/bd-d01-auth-v0.2.md` (APPROVED 2026-12-12) |
| Test Evidence | `ai/context/project-status.md` §M7.2 Testing |
| M7.3 Plan | `ai/plans/m7-3-design-plan-v0.1.md` |

---

## 6. PENDING (Out of Scope)

| Item | Reason |
|---|---|
| Manager AuthZ (QA-D01-21/22) | Default deny; blocks Manager scope only |
| Bucket4j rate limiting | Blocks public deploy; deferred to M7.3/M8 |
| Real CI/CD GitHub API | M7.3 WP2 scope |
| AWS deployment | Deployment design phase |
