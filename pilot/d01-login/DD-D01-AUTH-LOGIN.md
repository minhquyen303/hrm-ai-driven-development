# Detailed Design — D01 Authentication Login

| Metadata | Giá trị |
| --- | --- |
| Document ID | DD-D01-AUTH-LOGIN |
| Version | 0.1 |
| Status | Draft |
| Related Documents | BD-D01-AUTH-LOGIN v0.1 (Approved), RD-D01-AUTH-LOGIN v0.1, OpenAPI-D01-AUTH-LOGIN v0.1 |
| Domain / Scope | D01 Authentication & Authorization — Login Function |
| Owner / Updated | AI Assistant / 2026-12-06 10:00 UTC+7 |

> Pilot test artifact for template validation.

## 1. Phạm vi & Mapping

| DD ID | BD ID | Component / Operation / Màn hình | Trách nhiệm |
| --- | --- | --- | --- |
| DD-D01-01 | BD-D01-FN-01 | AuthController.login() | REST endpoint, validation, delegate to service |
| DD-D01-02 | BD-D01-FN-01 | AuthService.authenticate() | Business logic: lookup, verify, lockout, JWT generation |
| DD-D01-03 | BD-D01-FN-01 | JwtService.generate() | JWT token creation with claims |
| DD-D01-04 | BD-D01-FN-01 | BruteForceService.checkAndRecord() | Failed attempt tracking, lockout evaluation |
| DD-D01-05 | BD-D01-FN-01 | AuditService.logLogin() | Audit log persistence (async) |
| DD-D01-06 | BD-D01-DATA-01 | AccountJpaRepository | Spring Data JPA repository for Account |
| DD-D01-07 | BD-D01-DATA-02 | AuditLogJpaRepository | Spring Data JPA repository for AuditLog |
| DD-D01-08 | BD-D01-DATA-01 | Account Entity | JPA entity mapping to accounts table |
| DD-D01-09 | BD-D01-DATA-02 | AuditLog Entity | JPA entity mapping to audit_logs table |

## 2. Contract & Xử lý

| DD ID | Input / Validation | Output / Error | Quyền / Phạm vi Dữ liệu | OpenAPI Operation / Link |
| --- | --- | --- | --- | --- |
| DD-D01-01 | LoginRequest: email@NotNull@Email, password@NotNull@Size(min=12,max=72) | LoginResponse: token, accountId, email, role, employeeId / 400,401,403,423,500 | Public endpoint | OpenAPI-D01-01 POST /api/auth/login |
| DD-D01-02 | email, password (validated) | LoginResult: token, accountId, email, role, employeeId / DomainError | Internal service | N/A (internal) |
| DD-D01-03 | Account entity | JWT String (HS256, 30min, claims: accountId, email, role, employeeId, iat, exp) | Internal service | N/A (internal) |
| DD-D01-04 | email, success(boolean) | void / BruteForceResult: locked, remainingAttempts, lockedUntil | Internal service | N/A (internal) |
| DD-D01-05 | AuditEvent: type, email, accountId?, ip, userAgent, success, details | void (async, fire-and-forget) | Internal service | N/A (internal) |

### 2.1 Sequence Diagram

```mermaid
sequenceDiagram
  participant Client
  participant AuthController
  participant AuthService
  participant AccountRepository
  participant BruteForceService
  participant JwtService
  participant AuditService
  participant DB
  Client->>AuthController: POST /api/auth/login {email, password}
  AuthController->>AuthService: authenticate(email, password, ip, userAgent)
  AuthService->>AccountRepository: findByEmailIgnoreCase(email)
  alt Account not found
    AuthService->>BruteForceService: recordFailure(email, false)
    AuthService->>AuditService: logLogin(FAILED, email, null, ip, ua, false)
    AuthService-->>AuthController: throw UnauthorizedError
  else Account found
    AuthService->>AuthService: check status=ACTIVE, not locked
    alt Account INACTIVE or locked
      AuthService->>AuditService: logLogin(FAILED, email, accountId, ip, ua, false)
      AuthService-->>AuthController: throw ForbiddenError / LockedError
    else Account valid
      AuthService->>AuthService: verifyPassword(password, passwordHash)
      alt Password invalid
        AuthService->>BruteForceService: recordFailure(email, false)
        AuthService->>AuditService: logLogin(FAILED, email, accountId, ip, ua, false)
        AuthService-->>AuthController: throw UnauthorizedError
      else Password valid
        AuthService->>BruteForceService: recordFailure(email, true)  // resets counter
        AuthService->>JwtService: generate(account)
        AuthService->>AuditService: logLogin(SUCCESS, email, accountId, ip, ua, true)
        AuthService-->>AuthController: LoginResult(token, accountId, email, role, employeeId)
      end
    end
  end
  AuthController-->>Client: 200 OK {token, accountId, email, role, employeeId}
```

### 2.2 State Transitions (Account Entity)

| Entity | Current State | Event | Next State | Guard Condition | Action / Side Effect |
| --- | --- | --- | --- | --- | --- |
| Account | ACTIVE, failed_count < 5 | Login Success | ACTIVE, failed_count=0, locked_until=null, last_login_at=now, token_version++ | password valid | JWT issued, audit SUCCESS |
| Account | ACTIVE, failed_count < 5 | Login Fail (wrong pass) | ACTIVE, failed_count+1, locked_until=now+15min (if count=5) | password invalid | audit FAILED |
| Account | ACTIVE, failed_count ≥ 5, locked_until > now | Login Attempt | ACTIVE (unchanged) | locked_until > now | 423 Locked, audit FAILED |
| Account | ACTIVE, failed_count ≥ 5, locked_until ≤ now | Login Success | ACTIVE, failed_count=0, locked_until=null | password valid, lock expired | JWT issued, audit SUCCESS |
| Account | INACTIVE | Any Login | INACTIVE (unchanged) | status=INACTIVE | 403 Forbidden, audit FAILED |

### 2.3 Concurrency & Idempotency

| Operation | Strategy | Implementation Detail |
| --- | --- | --- |
| Login | Optimistic Lock (version) on Account | `@Version Long version` on Account entity; retry on ObjectOptimisticLockingFailureException |
| Brute-force counter | DB row lock (SELECT FOR UPDATE) | `@Lock(LockModeType.PESSIMISTIC_WRITE)` on findByEmail for update |
| JWT generation | Stateless, no server-side state | Idempotent for same credentials (but not replay-safe without nonce) |

## 3. Data & Flyway

| DD ID | Entity / Field / Constraint / Index | Owner | Migration / Compatibility / Recovery | Nguồn BD/RD |
| --- | --- | --- | --- | --- |
| DD-D01-08 | Account: id(UUID PK), email(VARCHAR(255) CI UNIQUE), password_hash(VARCHAR(255)), role(ENUM), status(ENUM), failed_login_count(INT DEFAULT 0), failed_login_window_start(TIMESTAMPTZ), locked_until(TIMESTAMPTZ), token_version(BIGINT DEFAULT 0), created_at, updated_at, last_login_at, version | D01 | V1__create-account-table.sql; backward compat; rollback: DROP TABLE | BD-D01-DATA-01 |
| DD-D01-09 | AuditLog: id(UUID PK), event_type(ENUM), account_email(VARCHAR(255)), actor_account_id(UUID FK nullable), ip_address(VARCHAR(45)), user_agent(TEXT), timestamp(TIMESTAMPTZ), details(JSONB) | D01 | V2__create-audit-log-table.sql; backward compat; rollback: DROP TABLE | BD-D01-DATA-02 |

### 3.1 Table Definitions

#### Table: `accounts`
| Column | Type | Nullable | Default | PK | FK | UK | Check | Index | Description |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| id | UUID | N | gen_random_uuid() | Y | N | N | N | Y | Primary key |
| email | VARCHAR(255) | N | - | N | N | Y | N | Y (CI) | Email (case-insensitive unique) |
| password_hash | VARCHAR(255) | N | - | N | N | N | N | N | BCrypt hash |
| role | VARCHAR(20) | N | 'EMPLOYEE' | N | N | N | Y (IN enum) | N | ADMIN/MANAGER/EMPLOYEE |
| status | VARCHAR(20) | N | 'ACTIVE' | N | N | N | Y (IN enum) | N | ACTIVE/INACTIVE |
| failed_login_count | INT | N | 0 | N | N | N | N | N | Failed attempts in window |
| failed_login_window_start | TIMESTAMPTZ | Y | NULL | N | N | N | N | N | Window start for counting |
| locked_until | TIMESTAMPTZ | Y | NULL | N | N | N | N | N | Lock expiry |
| token_version | BIGINT | N | 0 | N | N | N | N | N | For JWT invalidation |
| created_at | TIMESTAMPTZ | N | CURRENT_TIMESTAMP | N | N | N | N | N | Audit |
| updated_at | TIMESTAMPTZ | N | CURRENT_TIMESTAMP | N | N | N | N | N | Audit |
| last_login_at | TIMESTAMPTZ | Y | NULL | N | N | N | N | N | Last successful login |
| version | BIGINT | N | 0 | N | N | N | N | N | Optimistic lock |

#### Table: `audit_logs`
| Column | Type | Nullable | Default | PK | FK | UK | Check | Index | Description |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| id | UUID | N | gen_random_uuid() | Y | N | N | N | Y | Primary key |
| event_type | VARCHAR(30) | N | - | N | N | N | Y (IN enum) | Y | LOGIN_SUCCESS/LOGIN_FAILED/LOGOUT |
| account_email | VARCHAR(255) | N | - | N | N | N | N | Y | Email for querying |
| actor_account_id | UUID | Y | NULL | N | Y (accounts.id) | N | N | N | Actor (nullable for failed login) |
| ip_address | VARCHAR(45) | N | - | N | N | N | N | N | IPv4/IPv6 |
| user_agent | TEXT | Y | NULL | N | N | N | N | N | Client UA |
| timestamp | TIMESTAMPTZ | N | CURRENT_TIMESTAMP | N | N | N | N | Y | Event time |
| details | JSONB | Y | NULL | N | N | N | N | N | Extra context |

### 3.2 Flyway Migration Plan

| Migration ID | Description | Type | Compatibility | Rollback Plan |
| --- | --- | --- | --- | --- |
| V1__create-account-table.sql | Create accounts table with indexes | Schema | Backward + Forward | DROP TABLE accounts |
| V2__create-audit-log-table.sql | Create audit_logs table with indexes | Schema | Backward + Forward | DROP TABLE audit_logs |
| V3__add-account-email-ci-index.sql | Create unique index on lower(email) | Schema | Backward + Forward | DROP INDEX |

## 4. Cấu hình, Security & Test Seam

| DD ID | Dependency / Cấu hình (không chứa secret) | Test Scenario / Error Path | RD / AC ID |
| --- | --- | --- | --- |
| DD-D01-01 | `security.jwt.secret` (env), `security.jwt.ttl-minutes=30` | Missing secret → 500; Expired token → 401 | AC-D01-01 |
| DD-D01-02 | `security.bcrypt.cost=12` | Cost mismatch → verify fails | AC-D01-01 |
| DD-D01-04 | `security.brute-force.max-attempts=5`, `security.brute-force.window-minutes=15`, `security.brute-force.lockout-minutes=15` | 5 fails → lockout; window reset | AC-D01-11 |
| DD-D01-05 | `audit.async.enabled=true`, `audit.retention-days=30` | Async failure → log error, don't block login | AC-D01-13 |

### 4.1 Configuration Properties

| Property Key | Default | Environment Override | Description | Secret? |
| --- | --- | --- | --- | --- |
| security.jwt.secret | - | Y (required) | HS256 signing key (≥256-bit) | Yes (Secrets Manager) |
| security.jwt.ttl-minutes | 30 | Y | JWT expiration | No |
| security.bcrypt.cost | 12 | N | BCrypt work factor | No |
| security.brute-force.max-attempts | 5 | Y | Max failed attempts before lockout | No |
| security.brute-force.window-minutes | 15 | Y | Time window for counting | No |
| security.brute-force.lockout-minutes | 15 | Y | Lockout duration | No |
| audit.async.enabled | true | Y | Async audit logging | No |
| audit.retention-days | 30 | Y | Audit log retention | No |

### 4.2 Security Considerations

| Aspect | Decision / Implementation | Source |
| --- | --- | --- |
| Input Validation | Jakarta Validation on LoginRequest; email format, password length | Security Rules / BD-D01-FN-01 |
| Output Encoding | Jackson JSON serialization (auto) | Security Rules |
| SQL Injection | JPA parameter binding only; no native queries for login | Security Rules |
| Authentication | JWT HS256 validation in JwtAuthenticationFilter; token_version check | D01 BD / PERM-D01-AUTH |
| Authorization | Public endpoint (permitAll); others via PermissionEvaluationService | BD-D01-AUTH / PERM |
| Audit Logging | LOGIN_SUCCESS, LOGIN_FAILED, LOGOUT; async; no secrets in details | BD-D01-FN-01 / Security Rules |
| Rate Limiting | Spring Cloud Gateway / Bucket4j: 10 req/min per IP for /api/auth/login | NFR-D01-01 / Security Rules |
| CORS / CSP | Allowlist origins only; CSP: default-src 'self' | D01 BD / Security Rules |

### 4.3 Test Seams

| Component | Interface / Port | Mock Strategy | Test Data Builder |
| --- | --- | --- | --- |
| AuthService | AuthService (interface) | Mockito @Mock | AuthServiceTestBuilder |
| AccountRepository | AccountRepository (Spring Data) | @DataJpaTest with Testcontainers | AccountTestBuilder |
| BruteForceService | BruteForceService | Mockito @Mock | BruteForceTestBuilder |
| JwtService | JwtService | Mockito @Mock | JwtTestBuilder |
| AuditService | AuditService | Mockito @Mock (verify async call) | AuditTestBuilder |

## 5. Traceability Matrix

| BD ID | DD ID | OpenAPI Operation | Code File/Symbol | Migration | Test Case |
| --- | --- | --- | --- | --- | --- |
| BD-D01-FN-01 | DD-D01-01 | POST /api/auth/login | `AuthController.login()` | - | TC-D01-01 |
| BD-D01-FN-01 | DD-D01-02 | (internal) | `AuthService.authenticate()` | - | TC-D01-01, TC-D01-02 |
| BD-D01-FN-01 | DD-D01-03 | (internal) | `JwtService.generate()` | - | TC-D01-03 |
| BD-D01-FN-01 | DD-D01-04 | (internal) | `BruteForceService.checkAndRecord()` | - | TC-D01-02 |
| BD-D01-FN-01 | DD-D01-05 | (internal) | `AuditService.logLogin()` | - | TC-D01-04 |
| BD-D01-DATA-01 | DD-D01-08 | (schema) | `Account.java`, `AccountJpaRepository.java` | V1__create-account-table.sql | TC-D01-05 |
| BD-D01-DATA-02 | DD-D01-09 | (schema) | `AuditLog.java`, `AuditLogJpaRepository.java` | V2__create-audit-log-table.sql | TC-D01-04 |

## 6. Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
| --- | --- | --- | --- | --- |
| Pending | Pending | Unassigned | Pending | Pending |