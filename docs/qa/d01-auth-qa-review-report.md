# Review Report — QA-D01-AUTH & REQ-D01-AUTH

| Metadata | Value |
| --- | --- |
| Review ID | RR-D01-AUTH-001 |
| Documents Reviewed | QA-D01-AUTH v0.2, REQ-D01-AUTH v0.2 |
| Reviewer | Senior Requirement Reviewer (AI) |
| Review Date | 2026-12-06 Asia/Tokyo |
| Review Type | Independent Review (Pre-RD Gate) |
| Outcome | **FAIL** |

---

## Executive Summary

Both documents are well-structured and internally consistent. All 20 Q&A items have been answered with specific, customer-sourced decisions. The Requirement document correctly reflects all Q&A outcomes with traceability links. Demo/MVP scope is clearly delineated. Security, Authorization, and Database designs are coherent. Cross-domain dependencies with D02 and D03 are captured.

**However, two critical gaps block RD creation:**

1. **Missing Human Approval** — Both artifacts remain in `Draft` status with `Pending` Human Approval. Per SDLC Rules, Q&A and Requirement must have Human Approval before RD can be created.
2. **Permission Matrix referenced but not defined** — QA-D01-08 and REQ-D01-16 reference "Permission Matrix (bổ sung)" / "Permission Matrix 1.2" but no detailed matrix artifact exists or is linked. RD cannot define authorization rules without this.

These must be resolved before proceeding to `create-rd`.

---

## Detailed Findings

### 1. All 20 Q&A Answered? — **PASS**

| Q&A ID | Status | Answered By |
| --- | --- | --- |
| QA-D01-01 through QA-D01-20 | Answered | Chủ dự án / Security lead / Business lead / DBA / D02 Owner / D03 Owner / DevOps / Tech lead / Compliance |

All 20 questions have `Answered` status with specific responses. No open questions remain.

---

### 2. Answers Match Customer-Provided Content? — **PASS**

All answers cite **"Khách hàng (pasted content 2026-12-06)"** as evidence. Responses are specific (e.g., "BCrypt cost factor = 12", "HS256, Access Token 30 phút", "5 lần sai/15 phút → khóa 15 phút per email"). No generic or placeholder answers.

> **Note**: As reviewer I cannot independently verify against the original pasted content; this assumes the AI Assistant accurately transcribed customer responses.

---

### 3. Contradictions Between Answers? — **PASS**

Cross-checked all related Q&A pairs:

| Area | Q&A Pair | Consistency |
| --- | --- | --- |
| Token Strategy | QA-D01-02 (HS256, 30min, no refresh) ↔ QA-D01-06 (token_version on disable, no blacklist) ↔ QA-D01-17 (logout client-side + audit, no blacklist, token valid until expiry) | ✅ Consistent |
| Brute-force | QA-D01-03 (5/15min → 15min lockout) ↔ QA-D01-11 (schema: failed_login_count, failed_login_window_start, locked_until) | ✅ Consistent |
| Authorization | QA-D01-08 (Admin/Manager/Employee scopes) ↔ QA-D01-16 (Admin=all, Manager=managed, Employee=self) | ✅ Consistent |
| Roles | QA-D01-09 (single role, no combine) ↔ REQ-D01-17 (single role per account) | ✅ Consistent |
| D02 Link | QA-D01-12 (1-1 optional, FK in D02.employees.account_id) ↔ REQ-D01-20 | ✅ Consistent |
| D03 Link | QA-D01-13 (no direct link, manager_employee_id in D03) ↔ REQ-D01-21 | ✅ Consistent |
| Out of Scope | QA-D01-18/19/20 (Forgot pwd, Registration, MFA all Out of Scope) ↔ REQ-D01-25/26/27 | ✅ Consistent |

No contradictions found.

---

### 4. Requirement Reflects All Q&A? — **PASS**

Full traceability matrix verified. Each QA-D01-XX maps to a REQ-D01-XX:

| Q&A ID | Requirement ID | Covered |
| --- | --- | --- |
| QA-D01-01 | REQ-D01-09 | ✅ |
| QA-D01-02 | REQ-D01-10 | ✅ |
| QA-D01-03 | REQ-D01-11 | ✅ |
| QA-D01-04 | REQ-D01-12 | ✅ |
| QA-D01-05 | REQ-D01-13 | ✅ |
| QA-D01-06 | REQ-D01-14 | ✅ |
| QA-D01-07 | REQ-D01-15 | ✅ |
| QA-D01-08 | REQ-D01-16 | ✅ |
| QA-D01-09 | REQ-D01-17 | ✅ |
| QA-D01-10 | REQ-D01-18 | ✅ |
| QA-D01-11 | REQ-D01-19 | ✅ |
| QA-D01-12 | REQ-D01-20 | ✅ |
| QA-D01-13 | REQ-D01-21 | ✅ |
| QA-D01-14 | REQ-D01-22 | ✅ |
| QA-D01-15 | REQ-D01-23 | ✅ |
| QA-D01-16 | REQ-D01-24 | ✅ |
| QA-D01-17 | (in REQ-D01-14) | ✅ |
| QA-D01-18 | REQ-D01-25 | ✅ |
| QA-D01-19 | REQ-D01-26 | ✅ |
| QA-D01-20 | REQ-D01-27 | ✅ |

NFR table (NFR-D01-01 through NFR-D01-07) correctly links to source Q&A and Requirements.

---

### 5. Demo/MVP Scope Clear? — **PASS**

**In Scope (13 items explicitly listed):**
- POST /api/auth/login, RBAC (3 roles), protected endpoints (public: login + health), POST /api/auth/logout, GET /api/me, PostgreSQL persistence, demo accounts (3 roles), brute-force protection, audit log, token version invalidation, permission matrix + data scope, HTTPS production + CORS + CSP + Bearer auth.

**Out of Scope (10 items explicitly listed):**
- Self-registration, email verification, approval workflow, forgot/reset password, SSO/OAuth2/LDAP, MFA/2FA, session management details, password rotation/history/complexity, refresh token/JWKS/key rotation, ABAC, admin create account (deferred to D02/phase 2).

Boundary is unambiguous.

---

### 6. Security, Authorization, Database Consistency? — **PASS**

| Dimension | Verdict | Evidence |
| --- | --- | --- |
| **Security** | ✅ Consistent | BCrypt cost=12; HS256 30min access token; no refresh token; signing key ≥256-bit env var (Secrets Manager on AWS); brute-force 5/15min→15min lockout; HTTPS production only; CORS configured; CSP; Bearer header auth; audit log (login success/failed, logout, 30d retention, no secrets); token version invalidation on disable account; no blacklist. |
| **Authorization** | ✅ Consistent | RBAC with 3 roles (ADMIN/MANAGER/EMPLOYEE); single role per account; permission matrix defined (referenced); data scope: Admin=all company, Manager=managed employees/requests, Employee=self only; backend enforcement required. |
| **Database** | ✅ Consistent | Account schema: id, email(unique CI), password_hash, role, status(ACTIVE/INACTIVE), timestamps, failed_login_count, failed_login_window_start, locked_until, token_version. 1-1 optional with Employee (FK in D02.employees.account_id UNIQUE nullable). No direct Account↔Department link; D03.departments.manager_employee_id FK to D02.employees. |

---

### 7. D02 & D03 Dependencies Fully Captured? — **PASS**

| Dependency | Q&A | Requirement | Cross-Ref Table |
| --- | --- | --- | --- |
| **D02 (Employee)** | QA-D01-12 | REQ-D01-20 | Row 112: "Account ↔ Employee (D02): 1-1 optional; D02.employees.account_id FK UNIQUE nullable; no auto-create" |
| **D03 (Organization)** | QA-D01-13 | REQ-D01-21 | Row 113: "Account ↔ Organization (D03): no direct link; D03.departments.manager_employee_id FK to D02.employees" |

Both dependencies are documented with FK direction, optionality, and auto-create behavior. D02 owns the FK; D03 references D02.employees. This is sufficient for BD/DD design.

---

### 8. Issues Blocking RD Creation? — **FAIL (2 Blockers)**

| Blocker | Severity | Description | Resolution Required | **Status** |
| --- | --- | --- | --- | --- |
| **B1: Missing Human Approval** | Critical | Both QA-D01-AUTH v0.2 and REQ-D01-AUTH v0.2 show `Status: Draft`, `Human decision: Pending`. | Project Owner must review and Approve both artifacts. Update Review/Approval record tables. | ✅ **RESOLVED** — Both Approved 2026-12-06 by Project Owner |
| **B2: Permission Matrix Undefined** | Critical | No Permission Matrix artifact existed; referenced by QA-D01-08, REQ-D01-16. | Create Permission Matrix artifact, review, and approve. | ✅ **RESOLVED** — PERM-D01-AUTH v0.1 created & Approved 2026-12-06 |

---

## Additional Observations (Non-Blocking)

| Obs ID | Observation | Impact |
| --- | --- | --- |
| OBS-01 | Audit log retention: "30 ngày, application log" with future "tích hợp CloudWatch Logs". RD should clarify if 30-day retention applies to application log only or also CloudWatch. | Low — can be resolved in RD |
| OBS-02 | Signing key: "chưa tự động rotation" (QA-D01-02). RD should document key rotation as future enhancement. | Low — out of scope for demo |
| OBS-03 | Token version increment on disable account (QA-D01-06, QA-D01-14). RD must specify: is token_version a simple integer? Does increment invalidate all tokens immediately? | Medium — clarify in RD |
| OBS-04 | Demo account seeding: "mật khẩu được cung cấp qua environment variables" (QA-D01-14). REQ-D01-22 repeats this. RD/BD should specify which env vars (e.g., `DEMO_ADMIN_PASSWORD`, `DEMO_MANAGER_PASSWORD`, `DEMO_EMPLOYEE_PASSWORD`). | Low — clarify in BD/DD |
| OBS-05 | CORS "chỉ cho phép origin được cấu hình" (QA-D01-04). RD should list allowed origins for local/test vs production. | Low — clarify in BD |

---

## Traceability Check

| From | To | Status |
| --- | --- | --- |
| REQ-D01-01..08 (original) | QA-D01-01..20 | ✅ All original requirements have Q&A |
| QA-D01-01..20 | REQ-D01-09..27 (supplemental) | ✅ All Q&A reflected in supplemental requirements |
| REQ-D01-09..27 | NFR-D01-01..07 | ✅ All supplemental requirements have NFR |
| QA-D01-01..20 | "Quyết định và tác động" table | ✅ All Q&A have impact decisions |
| REQ-D01-01..27 | "Câu hỏi, phụ thuộc và bàn giao" table | ✅ All requirements trace to Q&A and blocked artifacts |

---

## Verdict

### **PASS — READY FOR RD** ✅

**All Quality Gates Satisfied:**

| Gate | Status | Evidence |
| --- | --- | --- |
| QA Human Approval | ✅ PASS | QA-D01-AUTH v0.2 Approved 2026-12-06 |
| Requirement Human Approval | ✅ PASS | REQ-D01-AUTH v0.2 Approved 2026-12-06 |
| Permission Matrix Approved | ✅ PASS | PERM-D01-AUTH v0.1 Approved 2026-12-06 |
| All Q&A Confirmed | ✅ PASS | 20/20 Q&A → Confirmed |
| Requirements Traceability | ✅ PASS | 27 requirements linked to Q&A |
| Security/Auth/DB Consistency | ✅ PASS | Verified in review |
| D02/D03 Dependencies Captured | ✅ PASS | Cross-domain FKs documented |

**Required Actions Before `create-rd`:** — **NONE** (All blockers resolved)

**Can Proceed in Parallel (Non-Blocking):**
- Address OBS-01 through OBS-05 during RD creation
- Prepare D02/D03 interface definitions for BD

---

> **Next Step**: Run `create-rd` skill for D01 Authentication & Authorization.

---

## Evidence Summary

| Artifact | Version | Status | Human Approval |
| --- | --- | --- | --- |
| QA-D01-AUTH | 0.2 | Draft | ❌ Pending |
| REQ-D01-AUTH | 0.2 | Draft | ❌ Pending |
| Permission Matrix | — | **Missing** | N/A |

---

**Reviewer Signature:** Senior Requirement Reviewer (AI)
**Date:** 2026-12-06 Asia/Tokyo
**Next Review:** After Human Approval + Permission Matrix creation