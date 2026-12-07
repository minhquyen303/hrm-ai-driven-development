# Basic Design — D01 Authentication & Authorization

| Metadata          | Value                                                                                                                                                                                                                                                                                                                                                                          |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Document ID       | BD-D01-AUTH                                                                                                                                                                                                                                                                                                                                                                    |
| Version           | 0.1                                                                                                                                                                                                                                                                                                                                                                            |
| Status            | **Approved**                                                                                                                                                                                                                                                                                                                                                             |
| Related Documents | RD-D01-AUTH (docs/rd/d01-auth-rd.md v0.1 **Approved**), PERM-D01-AUTH (docs/design/permission-matrix-d01.md v0.1 **Approved**), REQ-D01-AUTH (docs/requirements/d01-auth-requirement.md v0.2 **Approved**), QA-D01-AUTH (docs/qa/d01-auth-qa.md v0.2 **Approved**), ai/context/architecture.md, ai/context/tech-stack.md, ai/context/security-rules.md |
| Domain / Scope    | D01 — Authentication & Authorization                                                                                                                                                                                                                                                                                                                                          |
| Owner / Updated   | AI Assistant / 2026-12-06 Asia/Tokyo                                                                                                                                                                                                                                                                                                                                           |
| Human Approval    | Project Owner (minhquyen3031994) / 2026-12-06 Asia/Tokyo                                                                                                                                                                                                                                                                                                                       |

> TEMPLATE v1 — Pending Human Approval. Sao chép sang vị trí artifact thích hợp, thay metadata/placeholder; không ghi đè template. ID là placeholder, không áp chuẩn ID toàn dự án. N/A cần lý do; thiếu thông tin ghi Pending/Q&A. Không dữ liệu thật hoặc secret.
> Áp dụng Quality Gates, SDLC Rules và traceability matrix.

## 1. Mục tiêu và Coverage RD

| BD ID     | RD / NFR ID                                                         | Thành phần / Trách nhiệm                                                    | Quyết định / ADR                                                                               |
| --------- | ------------------------------------------------------------------- | ------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- |
| BD-D01-01 | RD-D01-01, RD-D01-03, RD-D01-06, NFR-D01-01, NFR-D01-02, NFR-D01-03 | Auth Module: Login, JWT issuance/validation, Brute-force protection             | Spring Security + JWT (HS256), BCrypt cost=12                                                     |
| BD-D01-02 | RD-D01-02, RD-D01-04, RD-D01-16, NFR-D01-06                         | Authorization Module: RBAC + Data Scope enforcement, Permission Matrix          | PERM-D01-AUTH v0.1; Spring Security method security                                               |
| BD-D01-03 | RD-D01-05, RD-D01-10, NFR-D01-05, NFR-D01-06                        | Audit Module: Login/Logout audit, Token version invalidation                    | Application log (30d), no blacklist, token_version++ on disable                                   |
| BD-D01-04 | RD-D01-07, RD-D01-18, RD-D01-19, RD-D01-20, RD-D01-21               | Account Data Module: Account schema, D02/D03 cross-domain FK                    | PostgreSQL, Flyway migration, D02.employees.account_id FK, D03.departments.manager_employee_id FK |
| BD-D01-05 | RD-D01-08, NFR-D01-04                                               | Demo/Seed Module: 3 demo accounts, env var passwords, local/test only           | Separate seed script, idempotent, conditional on profile                                          |
| BD-D01-06 | RD-D01-09, RD-D01-11, RD-D01-12, NFR-D01-04, NFR-D01-07             | Security Config: Public endpoints, HTTPS production, CORS, CSP, Password policy | Spring Security filter chain; CORS config; CSP headers                                            |
| BD-D01-07 | RD-D01-12                                                           | Out of Scope Enforcement: No forgot password, no registration, no MFA           | Explicit 404/403 for Out of Scope endpoints                                                       |

---

## 2. Kiến trúc và Ranh giới

### 2.1 Module Structure (Modular Monolith)

```mermaid
flowchart LR
    subgraph Frontend["Frontend (React + TS)"]
        UI_Login["Login Page"]
        UI_Me["Profile / Me"]
        UI_Admin["Admin Console"]
    end

    subgraph Backend["Backend (Spring Boot Modular Monolith)"]
        subgraph D01Auth["d01-auth Module"]
            AuthCtrl["AuthController<br/>POST /api/auth/login<br/>POST /api/auth/logout"]
            MeCtrl["MeController<br/>GET /api/me"]
            AuthSvc["AuthService<br/>login, validate, logout"]
            JwtSvc["JwtService<br/>issue, parse, validate"]
            BruteSvc["BruteForceService<br/>check, record, reset"]
            AuthzSvc["AuthorizationService<br/>checkPermission, checkDataScope"]
            AuditSvc["AuditService<br/>logLogin, logLogout"]
            AccountSvc["AccountService<br/>find, updateStatus, tokenVersion"]
            SeedSvc["DemoSeedService<br/>seedDemoAccounts"]
        end

        subgraph D02Emp["d02-employee Module (Future)"]
            EmpSvc["EmployeeService<br/>(reads account_id FK)"]
        end

        subgraph D03Org["d03-organization Module (Future)"]
            DeptSvc["DepartmentService<br/>(manager_employee_id FK)"]
        end

        SecConfig["SecurityConfig<br/>filter chain, CORS, CSP"]
        JwtFilter["JwtAuthenticationFilter"]
        MethodSec["@EnableMethodSecurity<br/>@PreAuthorize"]
    end

    subgraph DB["PostgreSQL"]
        AccTbl["accounts<br/>(id, email, password_hash, role, status, token_version, failed_login_*)"]
        AuditTbl["audit_logs<br/>(event, account_id, timestamp, request_id)"]
        EmpTbl["employees<br/>(id, account_id FK UNIQUE nullable, manager_id, ...)"]
        DeptTbl["departments<br/>(id, manager_employee_id FK → employees.id, ...)"]
    end

    UI_Login --> AuthCtrl
    UI_Me --> MeCtrl
    UI_Admin -.-> AuthCtrl
    UI_Admin -.-> MeCtrl

    AuthCtrl --> AuthSvc
    MeCtrl --> AuthSvc
    AuthCtrl --> JwtSvc
    AuthSvc --> BruteSvc
    AuthSvc --> AccountSvc
    AuthSvc --> AuditSvc
    MeCtrl --> AuthzSvc
    AuthzSvc --> AccountSvc
    AuthzSvc -.-> EmpSvc
    AuthzSvc -.-> DeptSvc

    JwtFilter --> JwtSvc
    JwtFilter --> AccountSvc
    JwtFilter --> AuthzSvc

    MethodSec --> AuthzSvc

    AccountSvc --> AccTbl
    AuditSvc --> AuditTbl
    EmpSvc --> EmpTbl
    DeptSvc --> DeptTbl

    SeedSvc --> AccTbl
```

### 2.2 Module Ownership & Dependencies

| Module                              | Owns                                                                          | Exposes (Interface)                                                                             | Depends On                                |
| ----------------------------------- | ----------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- | ----------------------------------------- |
| **d01-auth**                  | accounts, audit_logs tables; login, JWT, authz, brute-force, audit, demo seed | `AuthService`, `JwtService`, `AuthorizationService`, `AccountService`, `AuditService` | Spring Security, JJWT, BCrypt, PostgreSQL |
| **d02-employee** (future)     | employees table                                                               | `EmployeeService` (read account_id FK)                                                        | d01-auth: AccountService (read-only)      |
| **d03-organization** (future) | departments table                                                             | `DepartmentService` (read manager_employee_id FK)                                             | d02-employee: EmployeeService (read-only) |

**Key Principle**: D01 owns authentication & authorization logic. D02/D03 own their domain data but reference D01 via FK. D01 does **not** call D02/D03 directly — AuthorizationService uses Account entity only; data scope checks for Manager/Employee are implemented via repository queries joining D02/D03 tables (owned by D01 for authz purposes, or via cross-module query service).

---

## 3. Thiết kế Tổng thể

### 3.1 Luồng, API Boundary, Dữ liệu, Quyền, Lỗi, Transaction

| BD ID               | Luồng / UI / API Boundary                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | Dữ liệu Logic / Owner                                                                                                                                                                                                                                                                                                                                                                                                                     | Quyền / Lỗi / Transaction                                                                                                                                                                                        | RD ID              |
| ------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------ |
| **BD-D01-01** | **Login Flow**1. Client → POST /api/auth/login {email, password}2. AuthController → AuthService.login()3. AuthService → BruteForceService.checkLock()4. AuthService → AccountService.findByEmailIgnoreCase()5. AuthService → BCrypt.verify()6. Success: JwtService.issue() → JWT; AccountService.updateLastLoginResetFail(); AuditService.logLoginSuccess()7. Fail: AccountService.incrementFailedLogin(); BruteForceService.maybeLock(); AuditService.logLoginFailed()8. Return JWT or error                      | **Input**: email (CI unique), password (12-72 bytes)**Output**: JWT {access_token, token_type: Bearer, expires_in: 1800}**Owner**: d01-auth (accounts table)**Reads**: accounts (email, password_hash, role, status, token_version, failed_login_count, failed_login_window_start, locked_until)**Writes**: accounts (last_login_at, failed_login_count, failed_login_window_start, locked_until), audit_logs | **Permission**: Anonymous (public endpoint)**Errors**: 400 (validation), 401 (invalid creds/inactive), 423 (locked)**Transaction**: Single DB transaction for account updates + audit log insert | RD-D01-01,03,06,11 |
| **BD-D01-02** | **Get Current User**1. Client → GET /api/me (Authorization: Bearer)2. JwtFilter → JwtService.validate() → extract claims3. JwtFilter → AccountService.findByIdAndTokenVersion()4. MeController → MeService.getCurrentUser() → {accountId, email, role, status, employeeId?}                                                                                                                                                                                                                                        | **Input**: JWT (sub=accountId, role, token_version, exp)**Output**: accountId, email, role, status, employeeId (nullable)**Owner**: d01-auth (accounts table)**Reads**: accounts (id, email, role, status, employeeId, token_version)                                                                                                                                                                               | **Permission**: Authenticated (any role)**Errors**: 401 (invalid/expired token, token_version mismatch, inactive account)**Transaction**: Read-only                                              | RD-D01-06          |
| **BD-D01-03** | **Logout Flow**1. Client → POST /api/auth/logout (Authorization: Bearer)2. JwtFilter validates token3. AuthController → AuthService.logout() → AuditService.logLogout()4. Return 200 OK; Client clears token                                                                                                                                                                                                                                                                                                          | **Input**: JWT**Output**: 200 OK + audit_logs entry**Owner**: d01-auth (audit_logs table)**Writes**: audit_logs (event=LOGOUT, account_id, timestamp, request_id)                                                                                                                                                                                                                                                   | **Permission**: Authenticated**Errors**: 401 (invalid token)**Transaction**: Audit log insert                                                                                                    | RD-D01-05          |
| **BD-D01-04** | **Authorization Enforcement (per request)**1. JwtFilter validates JWT → sets SecurityContext (Authentication with role, accountId, token_version)2. For protected endpoints: MethodSecurity @PreAuthorize calls AuthorizationService.checkPermission(resource, action)3. AuthorizationService: reads Permission Matrix rules (static config), evaluates role + data scope4. Data Scope: if Manager → join D02.employees + D03.departments to filter managed; if Employee → filter self5. Pass → proceed; Fail → 403 | **Input**: Authentication (role, accountId), HttpServletRequest (method, path)**Owner**: d01-auth (AuthorizationService)**Reads**: accounts (role, status, token_version), employees (id, account_id, manager_id), departments (id, manager_employee_id)                                                                                                                                                                  | **Permission**: Role-based + Data-scope (PERM-D01-AUTH)**Errors**: 401 (unauthenticated), 403 (unauthorized/resource not in scope)**Transaction**: Read-only                                     | RD-D01-04,09       |
| **BD-D01-05** | **Account Status Management (Internal/Admin)**1. Admin action (future D02) → AccountService.updateStatus(accountId, status)2. If status = INACTIVE: account.token_version++3. Save account4. Subsequent JWT validation fails on token_version mismatch                                                                                                                                                                                                                                                                  | **Input**: accountId, newStatus (ACTIVE/INACTIVE)**Owner**: d01-auth (accounts table)**Writes**: accounts (status, token_version)                                                                                                                                                                                                                                                                                         | **Permission**: Admin (future D02 function)**Errors**: 404 (account not found)**Transaction**: Single update                                                                                     | RD-D01-07,10       |
| **BD-D01-06** | **Demo Account Seeding (Startup, local/test profile)**1. Spring Boot profile check (local/test only)2. DemoSeedService.run() reads env vars: DEMO_ADMIN_PASSWORD, DEMO_MANAGER_PASSWORD, DEMO_EMPLOYEE_PASSWORD3. For each role: BCrypt.hash(password, cost=12) → insert accounts (email=admin@demo, manager@demo, employee@demo; role; status=ACTIVE; token_version=1)4. Idempotent: upsert on email                                                                                                                   | **Input**: 3 env var passwords**Owner**: d01-auth (accounts table)**Writes**: accounts (3 rows)                                                                                                                                                                                                                                                                                                                           | **Permission**: Internal (startup)**Errors**: Log warning if env vars missing; skip seed**Transaction**: 3 inserts/upserts                                                                       | RD-D01-08          |
| **BD-D01-07** | **Security Configuration**- Public endpoints: POST /api/auth/login, GET /api/health- All others: authenticated + authorized- CORS: configured allowed origins (config prop)- CSP: restrictive headers- HTTPS: enforced in production (Spring Security requiresChannel)- Password validation: @Size(min=12, max=72) on login DTO                                                                                                                                                                                          | **Config**: SecurityFilterChain, CorsConfigurationSource, PasswordEncoder (BCrypt cost=12), JwtDecoder/Encoder (HS256)                                                                                                                                                                                                                                                                                                                | **NFR**: NFR-D01-02,03,04,07                                                                                                                                                                                 | RD-D01-09,11,12    |

---

### 3.2 Data Model (Logical)

#### accounts (D01 owned)

| Column                    | Type         | Constraints                                                         | Description                            |
| ------------------------- | ------------ | ------------------------------------------------------------------- | -------------------------------------- |
| id                        | BIGSERIAL    | PK                                                                  | Surrogate key                          |
| email                     | VARCHAR(255) | NOT NULL, UNIQUE (CI via citext or lower index)                     | Login identifier                       |
| password_hash             | VARCHAR(72)  | NOT NULL                                                            | BCrypt hash (cost=12, 60 chars + salt) |
| role                      | VARCHAR(20)  | NOT NULL, CHECK (role IN ('ADMIN','MANAGER','EMPLOYEE'))            | Single role per account                |
| status                    | VARCHAR(20)  | NOT NULL, DEFAULT 'ACTIVE', CHECK (status IN ('ACTIVE','INACTIVE')) | Account status                         |
| employee_id               | BIGINT       | NULLABLE, UNIQUE                                                    | FK to D02.employees.id (optional 1-1)  |
| token_version             | INTEGER      | NOT NULL, DEFAULT 1                                                 | Incremented on disable                 |
| failed_login_count        | INTEGER      | NOT NULL, DEFAULT 0                                                 | Brute-force counter                    |
| failed_login_window_start | TIMESTAMPTZ  | NULLABLE                                                            | Window start for 15min                 |
| locked_until              | TIMESTAMPTZ  | NULLABLE                                                            | Lockout expiry                         |
| last_login_at             | TIMESTAMPTZ  | NULLABLE                                                            | Last successful login                  |
| created_at                | TIMESTAMPTZ  | NOT NULL, DEFAULT now()                                             |                                        |
| updated_at                | TIMESTAMPTZ  | NOT NULL, DEFAULT now()                                             | Auto-updated                           |

**Indexes**: unique lower(email), idx_accounts_status, idx_accounts_employee_id

#### audit_logs (D01 owned)

| Column     | Type         | Constraints             | Description                                                 |
| ---------- | ------------ | ----------------------- | ----------------------------------------------------------- |
| id         | BIGSERIAL    | PK                      |                                                             |
| event      | VARCHAR(50)  | NOT NULL                | LOGIN_SUCCESS, LOGIN_FAILED, LOGOUT                         |
| account_id | BIGINT       | NULLABLE                | FK to accounts.id (nullable for failed login unknown email) |
| request_id | VARCHAR(100) | NULLABLE                | Correlation ID                                              |
| ip_address | VARCHAR(45)  | NULLABLE                | Client IP                                                   |
| user_agent | TEXT         | NULLABLE                |                                                             |
| metadata   | JSONB        | NULLABLE                | Extensible (e.g., failure_reason)                           |
| created_at | TIMESTAMPTZ  | NOT NULL, DEFAULT now() |                                                             |

**Retention**: Application-level 30 days (scheduled cleanup job or partitioned table). No password/JWT in metadata.

#### Cross-domain references (read-only for D01 authz)

| Table (Owner)             | Columns Used by D01                                                               | Purpose                                                                                         |
| ------------------------- | --------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| **D02.employees**   | id, account_id (FK→accounts.id, UNIQUE, nullable), manager_id (FK→employees.id) | Data scope: Manager's managed employees = employees where manager_id = current_user.employee_id |
| **D03.departments** | id, manager_employee_id (FK→employees.id)                                        | Manager assignment: department.manager_employee_id = manager's employee.id                      |

---

## 4. NFR và Lựa chọn

| NFR / RD ID                                                                                | Phương án đáp ứng                                                                                                                                                    | Dependency / Rủi ro                                                                          | ADR / Q&A |
| ------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- | --------- |
| **NFR-D01-01** (BCrypt cost=12)                                                      | Spring Security `BCryptPasswordEncoder(12)`                                                                                                                              | CPU cost ~100-300ms per hash; acceptable for login                                            | QA-D01-01 |
| **NFR-D01-02** (JWT HS256, 30min, no refresh, key ≥256-bit env)                     | `jjwt` library; signing key from `JWT_SIGNING_KEY` env var (base64, 32+ bytes); AWS Secrets Manager in prod                                                            | Key rotation manual (no JWKS); token cannot be revoked before expiry except via token_version | QA-D01-02 |
| **NFR-D01-03** (Brute-force 5/15min→15min lockout)                                  | BruteForceService with sliding window (failed_login_window_start, failed_login_count); lockout sets locked_until                                                           | Distributed: if multiple instances, need shared DB (OK, single DB); no Redis needed           | QA-D01-03 |
| **NFR-D01-04** (HTTPS prod, Bearer, CORS, CSP)                                       | `server.ssl.enabled=true` in prod profile; `SecurityFilterChain` requiresChannel HTTPS; `CorsConfigurationSource` from config; `ContentSecurityPolicyHeaderWriter` | Local HTTP allowed via profile; CORS origins configurable; CSP strict                         | QA-D01-04 |
| **NFR-D01-05** (Audit log 30d, app log, no secrets)                                  | AuditService writes to audit_logs table; scheduled `@Scheduled` cleanup job (cron daily) deletes >30d; structured logging (JSON) to stdout → CloudWatch                 | 30d retention at app level; CloudWatch retention separate; ensure no PII in metadata          | QA-D01-05 |
| **NFR-D01-06** (Logout client clear + audit; disable→token_version++; no blacklist) | Implemented in AuthService.logout() + AccountService.disable(); JwtFilter checks token_version on every request                                                            | Token valid until expiry if not disabled; no immediate revocation without blacklist           | QA-D01-06 |
| **NFR-D01-07** (Password min 12, max 72 bytes, no complexity)                        | `@Size(min=12, max=72)` on LoginRequest.password; BCrypt 72-byte limit enforced by encoder                                                                               | Client must enforce UTF-8 byte length; server validates                                       | QA-D01-07 |

---

## 5. Traceability: RD ↔ BD ↔ DD

```mermaid
flowchart LR
    REQ[REQ-D01-AUTH v0.2] <--> QA[QA-D01-AUTH v0.2]
    QA --> RD[RD-D01-AUTH v0.1]
    RD --> BD[BD-D01-AUTH v0.1]
    BD --> DD[DD-D01-AUTH Pending]
    DD --> API[OpenAPI Spec Pending]
    DD --> MIG[Flyway Migration Pending]
    BD -.-> PERM[PERM-D01-AUTH v0.1]
```

| RD ID     | BD ID(s)             | DD Target                                                  | API Target                   | Migration Target                                |
| --------- | -------------------- | ---------------------------------------------------------- | ---------------------------- | ----------------------------------------------- |
| RD-D01-01 | BD-D01-01            | AuthController, AuthService, JwtService, BruteForceService | POST /api/auth/login         | V1__create_accounts_table.sql                   |
| RD-D01-02 | BD-D01-02            | AuthorizationService (role check)                          | N/A (internal)               | N/A                                             |
| RD-D01-03 | BD-D01-01            | BruteForceService, AccountService (failed_login_*)         | N/A                          | V1__create_accounts_table.sql (columns)         |
| RD-D01-04 | BD-D01-02, BD-D01-04 | AuthorizationService (permission matrix + data scope)      | All protected endpoints      | N/A                                             |
| RD-D01-05 | BD-D01-03            | AuthController.logout, AuditService                        | POST /api/auth/logout        | V2__create_audit_logs_table.sql                 |
| RD-D01-06 | BD-D01-02            | MeController, JwtFilter, AccountService                    | GET /api/me                  | N/A                                             |
| RD-D01-07 | BD-D01-04, BD-D01-05 | AccountService, AccountRepository                          | Admin endpoints (future D02) | V1__create_accounts_table.sql                   |
| RD-D01-08 | BD-D01-06            | DemoSeedService (ConditionalOnProfile)                     | N/A                          | V3__seed_demo_accounts.sql (or separate script) |
| RD-D01-09 | BD-D01-07            | SecurityConfig, JwtFilter                                  | All endpoints                | N/A                                             |
| RD-D01-10 | BD-D01-03, BD-D01-05 | AuditService, AccountService.token_version                 | N/A                          | V1, V2                                          |
| RD-D01-11 | BD-D01-07            | SecurityConfig (PasswordEncoder)                           | N/A                          | N/A                                             |
| RD-D01-12 | BD-D01-07            | Explicit 404 for Out of Scope paths                        | N/A                          | N/A                                             |

---

## 6. Phụ thuộc Cross-Domain & Impact Analysis

| Dependency                   | Direction                                                              | BD Impact                                                                                                           | DD Impact                                                           | Status                             |
| ---------------------------- | ---------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------- | ---------------------------------- |
| **D02 (Employee)**     | D01 reads D02.employees (account_id, manager_id) for data scope        | AuthorizationService needs read access to D02 tables; D02 must create employees table first or same migration phase | Flyway: D02 migration before D01 authz queries, or same transaction | Documented in PERM-D01-AUTH Sec 12 |
| **D03 (Organization)** | D01 reads D03.departments (manager_employee_id) for Manager assignment | AuthorizationService joins D03 to resolve managed employees                                                         | Flyway: D03 migration before D01 authz queries                      | Documented in PERM-D01-AUTH Sec 12 |
| **D01 → D02**         | D02.employees.account_id FK → accounts.id (UNIQUE, nullable)          | D02 owns FK; D01 does not write it (no auto-create)                                                                 | D02 migration creates FK after accounts table exists                | QA-D01-12                          |
| **D01 → D03**         | D03.departments.manager_employee_id FK → D02.employees.id             | D03 owns FK; D01 reads for data scope                                                                               | D03 migration creates FK after D02 employees                        | QA-D01-13                          |

**No breaking changes to D02/D03 contracts** — D01 only reads. D02/D03 migrations must run before D01 authz queries are exercised.

---

## 7. Lựa chọn chưa chốt (Proposal / Q&A)

| ID                    | Chủ đề                        | Mô tả                                                                                                                                                                                | Cần quyết định                                                |
| --------------------- | -------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------- |
| **PROP-D01-01** | JWT Signing Key Rotation         | Hiện tại: manual rotation via env var redeploy. Phase 2: JWKS endpoint + automatic rotation?                                                                                         | Deferred to Phase 2 (Out of Scope D01)                            |
| **PROP-D01-02** | Audit Log Storage                | Hiện tại: PostgreSQL table + 30d cleanup. Production: CloudWatch Logs integration?                                                                                                   | ADR needed before DD if schema changes                            |
| **PROP-D01-03** | Data Scope Query Strategy        | Option A: AuthorizationService joins D02/D03 tables directly (simple, couples modules). Option B: D02/D03 expose `findManagedEmployeeIds(accountId)` interface (cleaner, more work). | Decision needed before DD; Option A for MVP, Option B for Phase 2 |
| **PROP-D01-04** | Concurrent Session Limit         | Out of Scope D01 (REQ-D01-42). Phase 2: track active sessions per account?                                                                                                             | Deferred                                                          |
| **PROP-D01-05** | Password Strength Meter (Client) | Out of Scope D01 (no complexity enforcement). Client-side UI only.                                                                                                                     | No BD impact                                                      |

---

## 8. Review và Human Approval Record

| AI Review / Target Version | Human Decision    | Approver                         | Thời điểm + Múi giờ | Evidence / Phạm vi                                                                                                                                                 |
| -------------------------- | ----------------- | -------------------------------- | ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Pending (this draft v0.1)  | **Approve** | Project Owner (minhquyen3031994) | 2026-12-06 Asia/Tokyo    | Full BD-D01-AUTH v0.1 — 7 BD IDs, module architecture, 7 flow designs, data model, 7 NFR mappings, traceability RD↔BD↔DD, cross-domain dependencies, 5 proposals |

> Chỉ ghi Approve / Request changes / Reject khi có quyết định thực tế đúng phiên bản. Template hoặc AI Review PASS không phê duyệt tài liệu sinh ra.
