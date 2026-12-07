# Domain Context — D01 Authentication & Authorization

| Metadata | Giá trị |
|---|---|
| Document ID | CTX-D01-AUTH |
| Version | 1.0 |
| Status | **Approved** |
| Source | REQ-D01-AUTH v0.2 **Approved**, QA-D01-AUTH v0.2 **Approved**, RD-D01-AUTH v0.1 **Approved**, PERM-D01-AUTH v0.1 **Approved**, BD-D01-AUTH v0.2 **Pending Review**, QA-D01-AUTH-BD v0.1 **Draft (3 Open Q&A)** |
| Related Documents | project-overview.md, business-context.md, architecture.md, tech-stack.md, glossary.md, decision-log.md, docs/requirements/d01-auth-requirement.md, docs/qa/d01-auth-qa.md, docs/rd/d01-auth-rd.md, docs/bd/d01-auth-bd.md, docs/design/permission-matrix-d01.md, docs/qa/d01-auth-bd-questions.md |

---

## 1. Domain Overview

**D01 Authentication & Authorization** là domain nền tảng chịu trách nhiệm kiểm soát truy cập vào hệ thống HRM. Nhân viên (Admin/Manager/Employee) đăng nhập bằng email/password, nhận JWT token, các lời gọi API nghiệp vụ sau đó được kiểm tra quyền bằng RBAC + Data Scope. Bao gồm quản lý trạng thái tài khoản, phòng thủ brute-force, audit log, cung cấp demo account.

---

## 2. Business Objective

| Objective ID | Description |
|---|---|
| BO-D01-01 | Cung cấp xác thực & phân quyền để chỉ user hợp pháp mới truy cập tính năng nghiệp vụ |
| BO-D01-02 | Thực hiện least privilege bằng role-based (3 vai trò) + data scope (toàn công ty/quản lý trực tiếp/chỉ mình) |
| BO-D01-03 | Đáp ứng yêu cầu bảo mật (password hash, JWT, brute-force, audit, token invalidation) |
| BO-D01-04 | Cung cấp an toàn 3 demo account cho 3 vai trò phục vụ dev/test |

---

## 3. Actors

| Actor | Role in D01 | Permissions (Summary) |
|---|---|---|
| **Admin** | Quản trị hệ thống | Full quyền mọi resource, disable account, xem audit log, quản lý demo account |
| **Manager** | Quản lý có cấp dưới | Đọc/cập nhật/phê duyệt nhân viên &申請 trong phạm vi quản lý, thao tác profile &申請 của mình |
| **Employee** | Nhân viên thông thường | Xem/cập nhật hạn chế profile của mình, tạo/theo dõi/hủy申請 của mình |
| **System** | Backend process | JWT validation, permission evaluation, audit log, account state transition, seeding |

> Chi tiết quyền xem **PERM-D01-AUTH v0.1**. Định nghĩa "managed" của Manager đang **QA-D01-21 Open**.

---

## 4. Business Scope

### 4.1 In Scope (MVP)

| Feature | Description | Approved Source |
|---|---|---|
| **Login** | POST /api/auth/login — email/password → JWT (HS256, 30min) | REQ-D01-01,10, QA-D01-01,02 |
| **Brute-force Protection** | 5 fails/15min → 15min lockout per email; reset on success | REQ-D01-11, QA-D01-03 |
| **Get Current User** | GET /api/me — accountId, email, role, status, employeeId(nullable) | REQ-D01-06,18, QA-D01-10 |
| **Logout** | POST /api/auth/logout — audit log + client token clear | REQ-D01-05,14, QA-D01-05,17 |
| **Authorization Enforcement** | All protected endpoints: RBAC + Data Scope (default deny) | REQ-D01-03,04,24, QA-D01-08,15,16 |
| **Account Status & Token Version** | ACTIVE/INACTIVE; disable → token_version++ → old JWT rejected | REQ-D01-14,19, QA-D01-06,11 |
| **Permission Matrix** | Resource×Action×Role (Admin/Manager/Employee) with SCOPED | PERM-D01-AUTH v0.1 |
| **Audit Log** | LOGIN_SUCCESS, LOGIN_FAILED, LOGOUT; 30d app log; no secrets | REQ-D01-13, QA-D01-05 |
| **Demo Accounts** | 3 roles × 1 account; passwords from env vars; local/test only | REQ-D01-22, QA-D01-14 |
| **Public Endpoints** | POST /api/auth/login, GET /api/health only | REQ-D01-23, QA-D01-15 |
| **Password Policy** | Min 12 chars, max 72 bytes UTF-8; no complexity/expiry/history | REQ-D01-15, QA-D01-07 |
| **Account Schema** | id, email(CI unique), password_hash, role, status, timestamps, failed_login_count, failed_login_window_start, locked_until, token_version | REQ-D01-19, QA-D01-11 |

### 4.2 Out of Scope (MVP)

| Feature | Reason |
|---|---|
| Self-registration, email verification, admin account creation | Deferred to D02 / Phase 2 (REQ-D01-26, QA-D01-19) |
| Forgot/Reset password | Out of Scope (REQ-D01-25, QA-D01-18) |
| MFA / 2FA | Out of Scope (REQ-D01-27, QA-D01-20) |
| SSO / OAuth2 / LDAP | Out of Scope |
| Refresh token, JWKS, key rotation | Out of Scope (no refresh token) |
| ABAC / Custom per-user permissions | Out of Scope (RBAC + Data Scope only) |
| Session management (timeout, concurrent sessions) | Out of Scope |
| Password rotation, complexity enforcement, history | Out of Scope |

---

## 5. Main Responsibilities

| Responsibility | Description |
|---|---|
| **R-D01-01** | Xác thực tài khoản (email/password → JWT issue) |
| **R-D01-02** | JWT validate, token_version check, account status check |
| **R-D01-03** | Quyết định quyền (Permission Matrix + Data Scope) |
| **R-D01-04** | Phát hiện & lockout brute-force |
| **R-D01-05** | Ghi audit log (login success/failed, logout) |
| **R-D01-06** | Quản lý trạng thái tài khoản (ACTIVE/INACTIVE, token_version) |
| **R-D01-07** | Cung cấp thông tin user hiện tại (/api/me) |
| **R-D01-08** | Seed demo account (local/test only) |
| **R-D01-09** | Quản lý ranh giới public/protected endpoint |

---

## 6. Main Functions (from RD/BD)

| Function ID | Name | Trigger | Outcome | RD/BD Ref |
|---|---|---|---|---|
| **FN-D01-01** | Sign In (Login) | POST /api/auth/login | JWT + audit LOGIN_SUCCESS / 401/423 + audit LOGIN_FAILED | UC-D01-01, BD-D01-FN-01 |
| **FN-D01-02** | Get Current Account | GET /api/me (Bearer) | Account summary (accountId, email, role, status, employeeId?) | UC-D01-02, BD-D01-FN-02 |
| **FN-D01-03** | Sign Out (Logout) | POST /api/auth/logout (Bearer) | 200 OK + audit LOGOUT; client clears token | UC-D01-03, BD-D01-FN-03 |
| **FN-D01-04** | Enforce Permissions & Data Scope | Every protected request | Allow / 403 Forbidden | UC-D01-04, BD-D01-FN-04 |
| **FN-D01-05** | Disable Account & Invalidate Tokens | Admin action (via D02) | status=INACTIVE, token_version++ | UC-D01-05, BD-D01-FN-05 |
| **FN-D01-06** | Prepare Demo Accounts | Local/test setup script | 3 accounts (ADMIN/MANAGER/EMPLOYEE) | BD-D01-FN-06 |
| **FN-D01-07** | Apply Public/Protected Boundary | Every request | Public: login/health; Others: auth+authz required | BD-D01-FN-07 |

---

## 7. Main Business Entities

| Entity | Owner | Key Attributes | Relationships |
|---|---|---|---|
| **Account** | D01 | id, email(CI unique), password_hash, role(ADMIN\|MANAGER\|EMPLOYEE), status(ACTIVE\|INACTIVE), created_at, updated_at, last_login_at, failed_login_count, failed_login_window_start, locked_until, token_version | 1:0..1 → Employee (D02 owns FK) |
| **Employee** | D02 | id, account_id (FK UNIQUE nullable), ... | 0..1:1 → Account; manager_employee_id ← Department (D03) |
| **Department** | D03 | id, parent_id, manager_employee_id (FK → Employee), ... | 1:0..1 → Employee (manager) |

> **Note**: D01 **không** có `employee_id`. `/api/me.employeeId` lấy qua link Account→Employee.

---

## 8. Related Domains

| Domain | Relationship | Integration Point |
|---|---|---|
| **D02 Employee** | D02 owns `employees.account_id` FK → D01 `accounts.id` | D01 `/api/me` resolves `employeeId`; D01 AuthZ queries D02 for Manager scope (QA-D01-21) |
| **D03 Organization** | D03 owns `departments.manager_employee_id` FK → D02 `employees.id` | D01 AuthZ uses D03 hierarchy for Manager scope (QA-D01-21); no direct Account↔Department link |
| **D04 Leave** | D04 owns leave requests; requester/approver are Employees | D01 AuthZ enforces request permissions per PERM-D01-AUTH §6 |
| **D05 Workflow** | D05 executes approval flows; approvers determined via D02/D03 | D01 AuthZ enforces workflow permissions per PERM-D01-AUTH §6 |

---

## 9. Related Documents (Approved)

| Document | Version | Status | Purpose |
|---|---|---|---|
| REQ-D01-AUTH | 0.2 | **Approved** | Requirements (27: 8 original + 19 supplemental) |
| QA-D01-AUTH | 0.2 | **Approved** | 20 Q&A all resolved |
| PERM-D01-AUTH | 0.1 | **Approved** | Permission Matrix (Resource×Action×Role) |
| RD-D01-AUTH | 0.1 | **Approved** | 12 RD IDs, 5 Use Cases, 23 AC, 7 NFR |
| BD-D01-AUTH | 0.2 | **Pending Review** | 7 Functions, 1 Screen, Logical Data, API, AuthZ, NFR mapping |
| QA-D01-AUTH-BD | 0.1 | **Draft** | 3 Open Q&A (Manager scope, Request scope, Unknown-email counter) |

---

## 10. Confirmed Decisions (Summary)

| Decision | Value | Source |
|---|---|---|
| Auth Method | Email + Password | REQ-D01-01 |
| Password Hash | BCrypt cost=12 | QA-D01-01, DEC-102 |
| JWT Algorithm | HS256 | QA-D01-02, DEC-103 |
| JWT TTL | 30 minutes | QA-D01-02, DEC-103 |
| Refresh Token | None | QA-D01-02, DEC-103 |
| JWT Signing Key | ≥256-bit env var; Secrets Manager on AWS | QA-D01-02, DEC-104 |
| Roles | ADMIN, MANAGER, EMPLOYEE (single per account) | QA-D01-09, DEC-105 |
| Brute-force | 5/15min → 15min lockout per email | QA-D01-03, DEC-106 |
| HTTPS | Production mandatory (ALB/CloudFront) | QA-D01-04, DEC-107 |
| CORS | Configured allowlist only | QA-D01-04, DEC-108 |
| CSP | Restrictive policy | QA-D01-04, DEC-109 |
| Audit Events | LOGIN_SUCCESS, LOGIN_FAILED, LOGOUT | QA-D01-05, DEC-111 |
| Audit Retention | 30 days, application log | QA-D01-05, DEC-111 |
| Token Revocation | Client clear + token_version on disable; no blacklist | QA-D01-06, DEC-112 |
| Password Policy | Min 12, Max 72 bytes, no complexity/expiry/history | QA-D01-07, DEC-113 |
| Permission Model | RBAC + Data Scope (Default Deny) | PERM-D01-AUTH, DEC-114 |
| Data Scope | Admin=All, Manager=Managed, Employee=Self | QA-D01-16, DEC-115 |
| /api/me Response | accountId, email, role, status, employeeId(nullable) | QA-D01-10, DEC-116 |
| Account Schema | 11 fields (see §7) | QA-D01-11, DEC-117 |
| Account↔Employee | Optional 1:1, D02 owns FK, no auto-create | QA-D01-12, DEC-118 |
| Department Manager | D03.manager_employee_id → D02.employees | QA-D01-13, DEC-119 |
| Demo Accounts | 3 roles, env passwords, local/test only | QA-D01-14, DEC-120 |
| Public Endpoints | POST /api/auth/login, GET /api/health | QA-D01-15, DEC-121 |
| Forgot/Reset Password | Out of Scope | QA-D01-18, DEC-122 |
| Account Registration | Out of Scope (D02/Phase 2) | QA-D01-19, DEC-123 |
| MFA/2FA | Out of Scope | QA-D01-20, DEC-124 |

---

## 11. Open Questions (Blockers)

| Q&A ID | Question | Affected Functions | Status |
|---|---|---|---|
| **QA-D01-21** | Manager "managed employees" definition: direct reports only? entire dept hierarchy? multi-dept assignment handling? | FN-D01-04 (AuthZ), D02/D03 scope queries | **Open** — Blocks Manager data scope implementation |
| **QA-D01-22** | Manager request approval scope: explicitly assigned only? all managed employees' requests? both? | FN-D01-04 (AuthZ), D04/D05 approval flow | **Open** — Blocks Manager request approval logic |
| **QA-D01-23** | Unknown email login failure counter: only existing accounts? unknown emails also locked? storage? | FN-D01-01 (Login), Brute-force impl | **Open** — Blocks brute-force detail implementation |

> These are recorded in **QA-D01-AUTH-BD v0.1**. Dependent DD/impl stops until resolved.

---

## 12. Implementation Status

| Component | Status | Notes |
|---|---|---|
| Backend: Account Entity/Repository | ❌ Not Created | DD needed |
| Backend: Login Controller/Service | ❌ Not Created | DD needed |
| Backend: JWT Issue/Validate Filter | ❌ Not Created | DD needed |
| Backend: Permission Evaluation Service | ❌ Not Created | DD needed (requires QA-D01-21/22) |
| Backend: Brute-force Counter Service | ❌ Not Created | DD needed (requires QA-D01-23) |
| Backend: Audit Logging | ❌ Not Created | DD needed |
| Backend: Account Status/Token Version Mgmt | ❌ Not Created | DD needed |
| Backend: Demo Account Seeder | ❌ Not Created | DD needed |
| Backend: Flyway Migrations (D01) | ❌ Not Created | DD needed |
| Backend: OpenAPI Spec (D01) | ❌ Not Created | DD needed |
| Frontend: Login Page | ❌ Not Created | BD wireframe exists; DD needed |
| Frontend: Auth Context / Token Storage (memory) | ❌ Not Created | DD needed |
| Frontend: Logout Handling | ❌ Not Created | DD needed |
| Frontend: /api/me Integration | ❌ Not Created | DD needed |
| Integration Tests | ❌ Not Created | Test phase |

---

## 13. Key Constraints & Principles

| Constraint | Description |
|---|---|
| **No Direct DB Access Across Domains** | D01 không đọc trực tiếp table D02/D03/D04/D05. Lấy scope info qua interface (DD/ADR quyết định) |
| **Backend Enforcement** | Permission check bắt buộc ở backend. Chỉ ẩn UI frontend là không đủ. |
| **Stateless JWT** | Không server-side session, không blacklist. Dùng token_version để invalidate. |
| **Synthetic Data Only** | Demo account included: không dùng real data, real password. |
| **Secrets Outside Git** | JWT signing key, DB password trong .env / Secrets Manager. Cấm commit. |
| **Default Deny** | Resource×Action×Role không có trong Permission Matrix = DENY. |

---

## 14. Related Documents

- [Project Overview](../project-overview.md)
- [Business Context](../business-context.md)
- [Architecture](../architecture.md)
- [Technology Stack](../tech-stack.md)
- [Glossary](../glossary.md)
- [Decision Log](../decision-log.md)
- [Project Status](../project-status.md)
- [Approved Artifacts (docs/)](../../requirements/d01-auth-requirement.md, ../../qa/d01-auth-qa.md, ../../rd/d01-auth-rd.md, ../../bd/d01-auth-bd.md, ../../design/permission-matrix-d01.md, ../../qa/d01-auth-bd-questions.md)