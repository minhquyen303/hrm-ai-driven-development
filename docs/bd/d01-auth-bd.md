# Basic Design — D01 Authentication & Authorization

| Metadata | Value |
| --- | --- |
| Document ID | BD-D01-AUTH |
| Version | 0.2 |
| Status | **Draft** |
| Related Documents | RD-D01-AUTH v0.1 (docs/rd/d01-auth-rd.md), REQ-D01-AUTH v0.2, QA-D01-AUTH v0.2, PERM-D01-AUTH v0.1, RR-RD-D01-AUTH-001 findings, QA-D01-23, ai/context/tech-stack.md, ai/rules/global/architecture-rules.md, ai/rules/global/security-rules.md |
| Domain / Scope | D01 — Authentication & Authorization |
| Owner / Updated | SDLC Agent / 2026-12-11 Asia/Tokyo |
| Human Approval | Pending Independent Review & Human Approval |

> **MANDATORY GOVERNANCE NOTE**: This document is Basic Design (BD) version 0.2 for D01 Login MVP, created under MVP Standard governance. It incorporates required updates from RR-RD-D01-AUTH-001 findings and QA-D01-23. It contains function-driven architecture, screen/flow designs, database schema design, API overviews, authorization models, security mechanisms, and traceability. It remains Draft until independent review and Human Approval are evidenced.

---

## 1. System Architecture & Component Design (BD-D01-01)

### 1.1 Architecture Context
D01 Authentication & Authorization is built as part of the HRM Modular Monolith backend (Spring Boot 3.5.16, Java 21) and React 19 / TypeScript 5.9.3 Single Page Application (SPA), communicating via REST API (OpenAPI 3.0 contract-first). Data persistence is handled by PostgreSQL 17 via Spring Data JPA and Flyway migrations.

### 1.2 Authentication & Login Flow (BD-D01-01)
- **Endpoint**: `POST /api/auth/login` (Public, no authentication required per REQ-D01-12 / RD-D01-09).
- **Request Payload**: `{ "email": "string", "password": "string" }`
- **Validation**:
  - Email format validation; password length between 12 and 72 bytes UTF-8 (REQ-D01-15, NFR-D01-07).
- **Processing Logic (incorporating QA-D01-23 Option A)**:
  1. Lookup account by email (case-insensitive query).
  2. **Unknown email handling**:
     - Log audit event `LOGIN_FAILED` with `account_id = null`, `email` (or hashed/masked per security rules), and timestamp.
     - Return generic HTTP `401 Unauthorized` `{ "error": "Invalid email or password" }`.
     - **No persistent rate-limiting counter** for unknown emails to prevent resource exhaustion / enumeration denial of service.
  3. **Existing accounts**:
     - Check account status (`status = ACTIVE`). If inactive, return `403 Forbidden` and log audit `LOGIN_FAILED`.
     - Check lockout status (`locked_until < now`). If currently locked (`locked_until >= now`), return `423 Locked` and log audit `LOGIN_FAILED`.
     - Verify password using BCrypt with cost factor 12 (`BCrypt.checkpw(password, password_hash)` per BR-D01-01 / REQ-D01-09).
     - **If password verification fails**:
       - Increment `failed_login_count` by 1.
       - If `failed_login_window_start` is null, set `failed_login_window_start = now`.
       - If `failed_login_count >= 5` within the 15-minute window (`now - failed_login_window_start <= 15 minutes`), set `locked_until = now + 15 minutes` (brute-force lockout per REQ-D01-11 / BR-D01-02).
       - Log audit event `LOGIN_FAILED` with `account_id`, timestamp, and reason.
       - Return HTTP `401 Unauthorized` (or `423 Locked` if newly locked).
     - **If password verification succeeds**:
       - Reset `failed_login_count = 0`, `failed_login_window_start = null`, `locked_until = null`.
       - Update `last_login_at = now`.
       - Generate JWT Access Token (HS256 signature, 30-minute TTL, claims: `sub` = accountId, `email`, `role`, `token_version`).
       - Log audit event `LOGIN_SUCCESS` with `accountId`, timestamp.
       - Return HTTP `200 OK` with `{ "access_token": "...", "token_type": "Bearer", "expires_in": 1800, "account": { ... } }`.

---

## 2. Logout Flow & Audit Log Structure (BD-D01-03)

### 2.1 Logout Flow (BD-D01-03)
- **Endpoint**: `POST /api/auth/logout` (Authenticated via Bearer token).
- **Processing Logic**:
  1. Extract and validate JWT from `Authorization: Bearer <token>` header (signature, expiration, `token_version` check).
  2. Record audit log entry.
  3. Return HTTP `200 OK` `{ "message": "Logged out successfully" }`.
  4. Client-side: Clear JWT token from memory/local storage and redirect to login.
  - *Note*: Stateless JWT; no server-side token blacklist is required per REQ-D01-14 / BR-D01-10; token invalidation is handled via client clearing and `token_version` rotation on account disable.

### 2.2 Audit Log Entry Structure (FIND-01 / REQ-D01-13)
All security-relevant events (`LOGIN_SUCCESS`, `LOGIN_FAILED`, `LOGOUT`) are recorded to the application audit log with the following standardized JSON/structured log structure:
```json
{
  "event": "LOGIN_SUCCESS | LOGIN_FAILED | LOGOUT",
  "accountId": "UUID or null (for unknown email failures)",
  "email": "masked or provided email (no plaintext passwords)",
  "timestamp": "2026-12-11T08:00:00Z",
  "requestId": "optional correlation ID for tracing",
  "ipAddress": "client IP (anonymized where required)",
  "userAgent": "client user agent string"
}
```

---

## 3. Account Status & Token Version Management (BD-D01-05)

### 3.1 Account Status Transition & Token Invalidation (FIND-02 / REQ-D01-14, REQ-D01-19)
- **Statuses**: `ACTIVE`, `INACTIVE`.
- **Disable Operation (`ACTIVE` → `INACTIVE`)**:
  - When an account is disabled by an administrator, the backend updates `status = INACTIVE` and **increments `token_version` by 1** (`token_version = token_version + 1`).
  - As a result, any existing JWT issued prior to the disable operation contains an old `token_version` that no longer matches the database `token_version`. Subsequent requests using that JWT will fail the `token_version` check and return HTTP `401 Unauthorized` (BR-D01-07 / AC-D01-08).
- **Enable Operation (`INACTIVE` → `ACTIVE`) (FIND-02 Clarification)**:
  - When an account is re-enabled (`INACTIVE` to `ACTIVE`), **`token_version` does NOT change** (remains at its current value). Only disable/invalidation actions increment `token_version`.

---

## 4. Authorization & Permission Matrix Reference (BD-D01-04)

### 4.1 RBAC Roles & Permission Matrix Reference (FIND-03 / REQ-D01-02, REQ-D01-16)
- **Roles**: `ADMIN`, `MANAGER`, `EMPLOYEE` (Single role per account per BR-D01-04).
- **Resource Groups Reference**: As defined in `PERM-D01-AUTH` Sec 3-9, authorization enforcement covers the following resource groups:
  1. **Employee** (`/api/employees/**`)
  2. **Department** (`/api/departments/**`)
  3. **Position** (`/api/positions/**`)
  4. **Request** (`/api/requests/**` - Leave/Overtime/etc.)
  5. **Profile / Account** (`/api/me`, `/api/accounts/**`)
  6. **Auth** (`/api/auth/**`)
  7. **Audit Log** (`/api/audit-logs/**`)

### 4.2 Data Scope Enforcement (FIND-04 / REQ-D01-24)
- **Admin**: Global access across all domains and data scopes.
- **Manager**: Scoped access to **Managed Employees** and their direct data/requests.
  - *Managed Employees definition per QA-D01-21 (Pending)*: Employees belonging to departments where the manager is designated as `manager_employee_id` in D03 Departments.
- **Employee**: Self-service access restricted strictly to own profile (`/api/me`) and own records.

---

## 5. Security & NFR-D01-04 Infrastructure Note (BD-D01-05)

### 5.1 Transport Security (FIND-05 / NFR-D01-04)
- **Local / Development Environment**: HTTP is explicitly allowed for local Docker Compose and developer environments (`http://localhost:8080`, `http://localhost:5173`).
- **Production Environment (AWS)**: HTTPS is strictly mandatory for all production traffic, terminated via Application Load Balancer (ALB) or CloudFront with TLS 1.2+, secure cookies, CORS allowlist, and security headers (HSTS, CSP, X-Content-Type-Options, X-Frame-Options).

---

## 6. Demo Account Seeding Use Case (BD-D01-07)

### 6.1 Demo Account Seeding Flow (FIND-06 / REQ-D01-22)
To facilitate local testing, evaluation, and demo environments without hardcoding credentials:
- **Execution Mechanism**: Spring Boot `CommandLineRunner` or Flyway post-migration script executed on application startup when enabled for local/test profiles.
- **Flow**:
  1. Read configuration / environment variables (`DEMO_ADMIN_PASSWORD`, `DEMO_MANAGER_PASSWORD`, `DEMO_EMPLOYEE_PASSWORD`). If environment variables are missing, fallback to secure generated defaults or skip seeding in production.
  2. Compute BCrypt hash (cost factor 12) for each password.
  3. **Upsert 3 accounts** idempotently based on email lookup:
     - `admin@demo` -> Role: `ADMIN`, Status: `ACTIVE`
     - `manager@demo` -> Role: `MANAGER`, Status: `ACTIVE`
     - `employee@demo` -> Role: `EMPLOYEE`, Status: `ACTIVE`
  4. Ensure idempotency: If the account email already exists, update password hash and role if configuration changed; do not duplicate rows on application restart.
  5. Log seeding completion to application log (without printing plaintext passwords).

---

## 7. Database Schema Overview (D01 Core Accounts)

| Table Name | Column Name | Type | Constraints | Description |
| --- | --- | --- | --- | --- |
| `accounts` | `id` | UUID | PK, DEFAULT gen_random_uuid() | Unique account identifier |
| | `email` | VARCHAR(255) | UNIQUE (Case-Insensitive), NOT NULL | User email address |
| | `password_hash` | VARCHAR(255) | NOT NULL | BCrypt hash (cost=12) |
| | `role` | VARCHAR(50) | NOT NULL, CHECK (role IN ('ADMIN','MANAGER','EMPLOYEE')) | Single role per account |
| | `status` | VARCHAR(50) | NOT NULL, DEFAULT 'ACTIVE', CHECK (status IN ('ACTIVE','INACTIVE')) | Account status |
| | `token_version` | INT | NOT NULL, DEFAULT 0 | Incremented on disable for JWT invalidation |
| | `failed_login_count` | INT | NOT NULL, DEFAULT 0 | Consecutive failed login attempts counter |
| | `failed_login_window_start`| TIMESTAMP | NULL | Window start time for brute-force tracking |
| | `locked_until` | TIMESTAMP | NULL | Lockout expiry timestamp |
| | `last_login_at` | TIMESTAMP | NULL | Timestamp of last successful login |
| | `created_at` | TIMESTAMP | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Creation timestamp |
| | `updated_at` | TIMESTAMP | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Last update timestamp |

---

## 8. Traceability Matrix (RD-D01 to BD-D01)

| RD ID | Requirement ID | BD Section | Design Feature / Mechanism | Status |
| --- | --- | --- | --- | --- |
| RD-D01-01 | REQ-D01-01, 09 | Sec 1.2 | Login flow, BCrypt cost=12, POST /api/auth/login | Draft |
| RD-D01-02 | REQ-D01-02, 17 | Sec 4.1 | 3 Roles (ADMIN, MANAGER, EMPLOYEE), single role | Draft |
| RD-D01-03 | REQ-D01-03, 11 | Sec 1.2 | Brute-force protection: 5 attempts/15min -> 15min lockout | Draft |
| RD-D01-04 | REQ-D01-04, 16, 24 | Sec 4.1, 4.2 | RBAC resource groups & Data Scope (Admin/Manager/Employee) | Draft |
| RD-D01-05 | REQ-D01-05, 14 | Sec 2.1 | Logout flow, client clear + audit log | Draft |
| RD-D01-06 | REQ-D01-06, 10, 18 | Sec 1.2, 1.3 | JWT HS256, 30min TTL, /api/me response | Draft |
| RD-D01-07 | REQ-D01-07, 19, 20, 21 | Sec 3.1, Sec 7 | Account schema, token_version invalidation, FK references | Draft |
| RD-D01-08 | REQ-D01-22 | Sec 6.1 | Demo Account Seeding UC (env vars, bcrypt, upsert 3 accounts) | Draft |
| RD-D01-09 | REQ-D01-12, 23 | Sec 1.2, 5.1 | Endpoint classification, public login & health, HTTPS prod | Draft |
| RD-D01-10 | REQ-D01-13, 14 | Sec 2.2, 3.1 | Audit log structure (LOGIN_SUCCESS/FAILED/LOGOUT), token_version | Draft |
| RD-D01-11 | REQ-D01-15 | Sec 1.2 | Password policy: min 12 chars, max 72 bytes | Draft |
| RD-D01-12 | REQ-D01-25..27 | Out of Scope | Forgot password, registration, MFA/2FA excluded | Draft |

---

## 9. Review and Human Approval Record

| Target | AI Review | Human Decision | Approver / Timestamp | Evidence / Scope |
| --- | --- | --- | --- | --- |
| BD-D01-AUTH v0.2 | Pending Independent Review | Pending | Pending | Incorporates FIND-01 to FIND-06 & QA-D01-23 updates |
