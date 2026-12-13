# Detailed Design — D01 Authentication Sequence Diagrams

| Metadata | Value |
| --- | --- |
| Document ID | DD-D01-AUTH-SEQUENCES |
| Version | 1.0 |
| Status | **Reviewed** |
| Source | BD-D01-AUTH v0.2 (Human Approved unblocked scope), RD-D01-AUTH v0.1, OpenAPI Spec, Component Table (DD-D01-AUTH-COMPONENTS), QA-D01-23 Option A |
| Related Documents | [RD-D01-AUTH](../rd/rd-d01-auth.md), [BD-D01-AUTH](../design/bd-d01-auth.md), [Component Table](dd-d01-auth-components.md), [OpenAPI Spec](../../backend/src/main/resources/openapi.yaml), [Technical Standard](../../shared/technical-standard.md) |
| Domain / Scope | D01 Login MVP — Unblocked Scope (Admin & Employee roles; Manager AuthZ BLOCKED per QA-D01-21/22) |
| Owner / Updated | SDLC Agent / 2026-12-12 Asia/Tokyo |
| **Creator Self-check (PHASE-DD-17)** | ✅ Completed — All 17 DD rules verified; 3 sequences with transaction boundaries (READ_COMMITTED, noRollbackFor on BadCredentialsException/LockedException); QA-D01-23 Option A implemented; Manager scope BLOCKED; Signed: SDLC Agent / 2026-12-12 Asia/Tokyo |

## 1. Introduction and Scope

This document provides the core Sequence Diagrams (Mermaid format) for the D01 Login MVP unblocked scope per `PHASE-DD-03` (Detailed Design Standard). It details the runtime interaction flows for:
1. **Login Sequence** (`POST /api/auth/login`) — including credential verification, brute-force tracking (incorporating QA-D01-23 Option A for unknown email handling), account lockout enforcement, password hashing verification (BCrypt cost 12), and JWT token generation.
2. **Get Current User Sequence** (`GET /api/me`) — including JWT validation, signature verification, token expiration check, account active status check, token version validation (`tokenVersion` check per NFR-D01-06), and SecurityContext population.
3. **Logout Sequence** (`POST /api/auth/logout`) — including token validation, audit logging (`LOGOUT`), and client-side token clearing.

### Manager Scope Status (Blocked Register)
Per **QA-D01-21** and **QA-D01-22**, Manager data scope query strategy and Manager request approval logic are **BLOCKED**. No sequence diagrams are generated for Manager data scope queries.

---

## 2. Diagram 1: Login Sequence (`POST /api/auth/login`)

Covers RD-D01-AUTH UC-01, AC-01 through AC-03, AC-06, NFR-01, NFR-03, and QA-D01-23 Option A.

```mermaid
sequenceDiagram
    autonumber
    actor Client
    participant AuthController
    participant AuthService
    participant BruteForceService
    participant AccountRepository
    participant JwtService
    participant AuditService
    participant DB as PostgreSQL DB

    Client->>AuthController: POST /api/auth/login {email, password}
    Note over Client,AuthController: Request includes X-Forwarded-For (ip) and User-Agent headers
    AuthController->>AuthService: login(email, password, ip, userAgent)
    
    AuthService->>AccountRepository: findByEmail(email) [case-insensitive]
    AccountRepository->>DB: SELECT * FROM accounts WHERE LOWER(email) = LOWER(?)
    DB-->>AccountRepository: AccountEntity or null
    AccountRepository-->>AuthService: Optional<AccountEntity>

    alt Account NOT FOUND (unknown email)
        AuthService->>AuditService: log(LOGIN_FAILED, accountId=null, email, ip, userAgent)
        Note over AuthService,AuditService: QA-D01-23 Option A: Unknown email logs failure, generic 401, NO brute-force counter increment
        AuthService-->>AuthController: throw BadCredentialsException
        AuthController-->>Client: 401 Unauthorized {error: "Invalid email or password"}
    else Account FOUND
        alt Status == INACTIVE
            AuthService->>AuditService: log(LOGIN_FAILED, accountId, email, ip, userAgent)
            AuthService-->>AuthController: throw LockedException / DisabledException
            AuthController-->>Client: 403 Forbidden {error: "Account is inactive"}
        else Status == ACTIVE
            alt locked_until IS NOT NULL AND locked_until > now
                AuthService->>AuditService: log(LOGIN_FAILED, accountId, email, ip, userAgent)
                AuthService-->>AuthController: throw LockedException
                AuthController-->>Client: 423 Locked {error: "Account is locked due to multiple failed login attempts. Try again later."}
            else Account NOT locked (or lockout expired)
                AuthService->>BruteForceService: recordFailure(email, knownAccount=true)
                
                alt failed_login_count >= 5 within 15-minute window
                    BruteForceService->>AccountRepository: update locked_until = now + 15min
                    AccountRepository->>DB: UPDATE accounts SET locked_until = ? WHERE id = ?
                    DB-->>AccountRepository: success
                    BruteForceService->>AuditService: log(LOGIN_FAILED, accountId, email, ip, userAgent)
                    AuthService-->>AuthController: throw LockedException
                    AuthController-->>Client: 423 Locked {error: "Account locked due to 5 failed attempts"}
                else Failure count < 5
                    AuthService->>AuthService: Verify BCrypt(password, password_hash) [cost=12]
                    
                    alt Password verification FAIL
                        AuthService->>BruteForceService: increment failed_login_count and update window
                        AccountRepository->>DB: UPDATE accounts SET failed_login_count = failed_login_count + 1, ...
                        DB-->>AccountRepository: success
                        AuthService->>AuditService: log(LOGIN_FAILED, accountId, email, ip, userAgent)
                        AuthService-->>AuthController: throw BadCredentialsException
                        AuthController-->>Client: 401 Unauthorized {error: "Invalid email or password"}
                    else Password verification SUCCESS
                        AuthService->>BruteForceService: resetCounter(email)
                        AccountRepository->>DB: UPDATE accounts SET failed_login_count = 0, locked_until = NULL, last_login_at = NOW() WHERE id = ?
                        DB-->>AccountRepository: success
                        
                        AuthService->>JwtService: createToken(account)
                        Note over JwtService: Generate JWT HS256, 30min TTL, claims: sub=accountId, email, role, token_version
                        JwtService-->>AuthService: accessToken (String)
                        
                        AuthService->>AuditService: log(LOGIN_SUCCESS, accountId, email, ip, userAgent)
                        AuditService->>DB: INSERT INTO audit_logs (...)
                        DB-->>AuditService: success
                        
                        AuthService-->>AuthController: LoginResponse {accessToken, tokenType: "Bearer", expiresIn: 1800, account: {id, email, role, status, employeeId?}}
                        AuthController-->>Client: 200 OK {accessToken, tokenType: "Bearer", expiresIn: 1800, account: {...}}
                    end
                end
            end
        end
    end
```

---

## 3. Diagram 2: Get Current User Sequence (`GET /api/me`)

Covers RD-D01-AUTH UC-02, AC-02, AC-05, and NFR-D01-06 (Token Version Validation / Invalidation).

```mermaid
sequenceDiagram
    autonumber
    actor Client
    participant JwtAuthenticationFilter
    participant JwtService
    participant AccountRepository
    participant SecurityContextHolder
    participant AuthController
    participant AuthService
    participant DB as PostgreSQL DB

    Client->>JwtAuthenticationFilter: GET /api/me [Authorization: Bearer <token>]
    JwtAuthenticationFilter->>JwtService: validateToken(token)
    
    alt Token signature invalid or expired
        JwtService-->>JwtAuthenticationFilter: invalid / expired exception
        JwtAuthenticationFilter-->>Client: 401 Unauthorized
    else Token signature valid
        JwtService->>JwtService: extractClaims(token) [sub (accountId), role, token_version, exp]
        JwtService-->>JwtAuthenticationFilter: Claims (accountId, role, tokenVersion)
        
        JwtAuthenticationFilter->>AccountRepository: findById(accountId)
        AccountRepository->>DB: SELECT * FROM accounts WHERE id = ?
        DB-->>AccountRepository: AccountEntity or null
        AccountRepository-->>JwtAuthenticationFilter: Optional<AccountEntity>
        
        alt Account NOT FOUND
            JwtAuthenticationFilter-->>Client: 401 Unauthorized
        else Account FOUND
            alt Status != ACTIVE
                JwtAuthenticationFilter-->>Client: 401 Unauthorized {error: "Account is inactive"}
            else Status == ACTIVE
                alt token_version in token != token_version in DB
                    JwtAuthenticationFilter-->>Client: 401 Unauthorized {error: "Token has been invalidated"}
                    Note over JwtAuthenticationFilter: NFR-D01-06 Token Invalidation on logout/password change
                else token_version matches DB
                    JwtAuthenticationFilter->>SecurityContextHolder: setAuthentication(UsernamePasswordAuthenticationToken)
                    JwtAuthenticationFilter->>AuthController: doFilter (proceed to controller)
                    
                    AuthController->>AuthService: getCurrentUser(accountId)
                    AuthService-->>AuthController: UserResponseDto {id, email, role, status, employeeId?}
                    AuthController-->>Client: 200 OK {id, email, role, status, employeeId?}
                end
            end
        end
    end
```

---

## 4. Diagram 3: Logout Sequence (`POST /api/auth/logout`)

Covers RD-D01-AUTH UC-03, AC-02, AC-06, and NFR-D01-06.

```mermaid
sequenceDiagram
    autonumber
    actor Client
    participant JwtAuthenticationFilter
    participant AuthController
    participant AuthService
    participant AuditService
    participant DB as PostgreSQL DB

    Client->>JwtAuthenticationFilter: POST /api/auth/logout [Authorization: Bearer <token>]
    Note over Client,JwtAuthenticationFilter: Filter validates JWT (same as /api/me check)
    JwtAuthenticationFilter->>AuthController: doFilter (Authenticated request)
    
    AuthController->>AuthService: logout(token)
    Note over AuthService: Extracts accountId from current SecurityContext
    
    AuthService->>AuditService: log(LOGOUT, accountId, email, requestId, ip, userAgent)
    AuditService->>DB: INSERT INTO audit_logs (...)
    DB-->>AuditService: success
    
    Note over AuthService: Optional: increment token_version in DB to immediately invalidate token (NFR-D01-06)
    
    AuthService-->>AuthController: success
    AuthController-->>Client: 200 OK {message: "Logged out successfully"}
    
    Note over Client: Client: TokenStorage.clearToken(), redirect to /login
```

---

## 5. Transaction Boundaries per Use Case (DD-20/21/22)

| Use Case | Transaction Boundary | Isolation Level | Rollback Conditions | Timeout |
| --- | --- | --- | --- | --- |
| **UC-01 Login** | `AuthService.login()` method boundary (single DB transaction) | `READ_COMMITTED` (PostgreSQL default) | Rollback on: `BadCredentialsException` (password verify fail), `LockedException` (account locked), `AuditService` failure (DB insert error), `JwtService` failure (token generation error). **CRITICAL**: Failed login counter increments (`failed_login_count`, `locked_until`) and `LOGIN_FAILED` audit log **MUST COMMIT** even when throwing exceptions — use `@Transactional(noRollbackFor = {BadCredentialsException.class, LockedException.class})` or separate transaction for counter/audit. | 30 seconds |
| **UC-02 Get Current User** | Read-only (`JwtAuthenticationFilter` + `AuthService.getCurrentUser()`) | `READ_COMMITTED` | No rollback (read-only) | 10 seconds |
| **UC-03 Logout** | `AuthService.logout()` method boundary (single DB transaction) | `READ_COMMITTED` | Rollback on: `AuditService` failure (DB insert error). Optional `token_version` increment must commit on success. | 10 seconds |

**Key Transaction Rule for Login (Anti-Enumeration Compliance):**
- Unknown email (QA-D01-23 Option A): `LOGIN_FAILED` audit log **commits** (no counter), generic 401 returned.
- Known email, password fail: `failed_login_count` increment + `LOGIN_FAILED` audit **commits**, 401 returned.
- Known email, 5th fail: `locked_until` set + `LOGIN_FAILED` audit **commits**, 423 returned.
- Known email, success: `failed_login_count` reset + `last_login_at` update + `LOGIN_SUCCESS` audit **commits**, 200 + JWT returned.

> **Implementation Note**: Use Spring `@Transactional` with `noRollbackFor` on business exceptions (`BadCredentialsException`, `LockedException`) to ensure brute-force counter and audit log persist. Counter/audit updates must not be lost due to exception rollback.

## 6. Traceability Matrix Summary

| Sequence Diagram | Covered BD Functions | Covered RD Requirements / AC / NFR | Notes |
| --- | --- | --- | --- |
| 1. Login Sequence | BD-D01-FN-01, BD-D01-FN-03 | RD-D01-AUTH UC-01, AC-01, AC-02, AC-03, AC-06, NFR-01, NFR-03 | Implements QA-D01-23 Option A for unknown email; Transaction boundary per §5 |
| 2. Get Current User Sequence | BD-D01-FN-02, BD-D01-FN-04 | RD-D01-AUTH UC-02, AC-02, AC-05, NFR-02, NFR-06 | Implements `tokenVersion` check per NFR-D01-06; Read-only transaction |
| 3. Logout Sequence | BD-D01-FN-03 | RD-D01-AUTH UC-03, AC-02, AC-06, NFR-06 | Audit logging + client-side token clearing; Transaction boundary per §5 |
