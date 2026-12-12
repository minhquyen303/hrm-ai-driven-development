# Detailed Design — D01 Authentication Security Configuration

| Metadata | Value |
| --- | --- |
| Document ID | DD-D01-AUTH-SECURITY |
| Version | 1.0 |
| Status | **Reviewed** |
| Source | BD-D01-AUTH v0.2, RD-D01-AUTH v0.1, OpenAPI Spec, Component Table, Validation Rules |
| Related Documents | [RD-D01-AUTH](../rd/rd-d01-auth.md), [BD-D01-AUTH](../bd/d01-auth-bd.md), [DD-D01-AUTH-COMPONENTS](dd-d01-auth-components.md), [DD-D01-AUTH-VALIDATION](dd-d01-auth-validation.md), [Security Rules](../../ai/rules/global/security-rules.md), [Architecture Rules](../../ai/rules/global/architecture-rules.md) |
| Domain / Scope | D01 Login MVP — Unblocked Scope (Admin & Employee roles; Manager AuthZ BLOCKED per QA-D01-21/22) |
| Owner / Updated | SDLC Agent / 2026-12-12 Asia/Tokyo |
| **Creator Self-check (PHASE-DD-17)** | ✅ Completed — All 17 DD rules verified; JWT config (HS256, 30min, token_version); SecurityConfig (permitAll login/health, JWT filter, CORS, CSRF disabled, security headers); AuthZ Service (Admin global, Employee self, Manager BLOCKED); Rate limiting (10/min/IP); Audit logging (JSON, 30-day retention, 3 events); Secrets externalized (env/AWS); CORS + TLS 1.2+; Manager scope BLOCKED; Signed: SDLC Agent / 2026-12-12 Asia/Tokyo |

---

## 1. Overview and Scope

This document specifies the complete security configuration for the D01 Login MVP backend and frontend infrastructure, in accordance with **PHASE-DD-11** and HRM technical, architectural, and security standards (`ai/rules/global/security-rules.md`).

The unblocked scope covers **Admin** and **Employee** roles. Manager authorization scope (`QA-D01-21` and `QA-D01-22`) is explicitly **BLOCKED** and excluded.

---

## 2. JWT Configuration (NFR-D01-02)

JSON Web Tokens (JWT) are configured and validated per **NFR-D01-02**, **BD-D01-AUTH**, and **RD-D01-AUTH UC-01/UC-02**:

- **Algorithm**: `HS256` (HMAC-SHA256) per NFR-D01-02.
- **Token TTL**: 30 minutes (180,000 milliseconds / 1,800 seconds) per NFR-D01-02. No refresh tokens in D01 MVP.
- **Signing Key**: Minimum 256-bit (>=32 bytes), loaded securely from environment variable `JWT_SECRET` (local) or AWS Secrets Manager (production). No hardcoded secrets permitted (`ai/rules/global/security-rules.md`).
- **Standard Claims**:
  - `sub`: Subject (Account ID UUID, type `String`)
  - `email`: Account email address (`String`)
  - `role`: Account role (`ADMIN` or `EMPLOYEE`)
  - `token_version`: Integer token version for immediate invalidation upon account disable (NFR-D01-06)
  - `exp`: Expiration timestamp (Epoch seconds)
  - `iat`: Issued at timestamp (Epoch seconds)
- **Token Version Invalidation Check**:
  - During every authenticated request, the `JwtAuthenticationFilter` and `JwtService` compare the `token_version` claim in the JWT against the `tokenVersion` property stored in the database (`AccountEntity.tokenVersion`) per **NFR-D01-06**.
  - If `jwt.token_version != account.tokenVersion` (e.g., account was disabled and re-enabled or disabled), validation fails and throws an `AuthenticationException` mapped to HTTP `401 Unauthorized` (BR-D01-07).

---

## 3. Spring Security Configuration (`SecurityConfig`)

Implemented in `com.hrm.config.SecurityConfig` (`DD-D01-CONF-01`), integrating with Spring Security 3.5.16 (`ai/context/tech-stack.md`):

- **Public Endpoints (Permit All)** per BD-D01-FN-06 and RD-D01-09:
  - `POST /api/auth/login`
  - `GET /api/health`
  - `GET /api/actuator/health`
- **Protected Endpoints**:
  - All other `/api/**` endpoints require authentication (`authenticated()`).
- **Authentication Filter Registration**:
  - `JwtAuthenticationFilter` (`DD-D01-FILTER-01`) is registered before `UsernamePasswordAuthenticationFilter` in the Spring Security filter chain.
- **CORS Configuration**:
  - Allowed origins loaded from configuration (`ALLOWED_ORIGINS` environment variable, e.g., `http://localhost:5173`, `http://localhost:3000`).
  - `allowCredentials(true)`
  - `maxAge(3600)`
  - Allowed methods: `GET`, `POST`, `PUT`, `DELETE`, `OPTIONS`.
  - Allowed headers: `Authorization`, `Content-Type`, `X-Requested-With`.
- **CSRF Protection**:
  - Disabled (`csrf().disable()`) because the architecture uses stateless REST APIs authenticated via Bearer JWT tokens.
- **Session Management**:
  - `SessionCreationPolicy.STATELESS` (no HTTP sessions created or maintained by Spring Security).
- **Security Headers (NFR-D01-04 Production Standard)**:
  - `X-Content-Type-Options: nosniff`
  - `X-Frame-Options: DENY`
  - `Content-Security-Policy: default-src 'self'`
  - Strict Transport Security (`HSTS`) enabled in production profiles.
- **Exception Handling**:
  - `AuthenticationEntryPoint` -> Returns HTTP `401 Unauthorized` with RFC 7807 `ErrorResponse`.
  - `AccessDeniedHandler` -> Returns HTTP `403 Forbidden` with RFC 7807 `ErrorResponse`.

---

## 4. Authentication Filter (`JwtAuthenticationFilter`)

Implemented as `OncePerRequestFilter` (`DD-D01-FILTER-01`):

1. **Token Extraction**: Extracts the `Authorization` header from incoming HTTP requests. If the header starts with `Bearer `, extracts the token string.
2. **Token Validation**: Delegates to `JwtService` to validate:
   - Cryptographic signature using `JWT_SECRET`.
   - Expiration time (`exp` > `now`).
   - `token_version` match against database account record (`NFR-D01-06`).
3. **Security Context Population**:
   - On successful validation, constructs a `UsernamePasswordAuthenticationToken` with `principal = accountId`, `credentials = null`, and `authorities = [RoleGrantedAuthority]`.
   - Sets the authentication token into the Spring `SecurityContextHolder`.
4. **Error Handling**:
   - On invalid signature, expired token, or `token_version` mismatch, throws an `AuthenticationException` which is caught by the `AuthenticationEntryPoint` and returned as HTTP `401 Unauthorized`.

---

## 5. Authorization Service (`AuthorizationService` — Partial Unblocked Scope)

Implemented in `com.hrm.authentication.service.AuthorizationService` (`DD-D01-SVC-04`):

- **Role Capabilities (Unblocked Scope)**:
  - **ADMIN**: Global access to all resources and endpoints.
  - **EMPLOYEE**: Self-only access (`/api/me`, own records and requests).
  - **MANAGER**: **BLOCKED** per `QA-D01-21` and `QA-D01-22`. No manager-specific authorization logic or data scope queries are implemented in D01 MVP.
- **Authorization Method**:
  - `boolean authorize(UUID accountId, String resource, String action)`: Evaluates whether the account has permission for the specified resource and action based on `PERM-D01-AUTH`.
- **Data Scope Filter**:
  - `Specification<T> getDataScopeFilter(UUID accountId)`: Returns a JPA `Specification` restricting data queries based on the user's role (Admin returns empty specification for global access; Employee returns filter restricting records to own account/employee ID).

---

## 6. Rate Limiting and Brute-Force Protection

- **API Rate Limiting (`POST /api/auth/login`)**:
  - Limit: 10 requests per minute per IP address (configurable via environment variables).
  - Implementation: Bucket4j rate-limiting filter or Spring Cloud Gateway rate limiter.
- **Brute-Force Account Lockout (NFR-D01-03, QA-D01-23 Option A)**:
  - Threshold: 5 failed login attempts per email within a 15-minute sliding window.
  - Lockout Duration: 15 minutes (`locked_until = now + 15 minutes`).
  - **QA-D01-23 Option A Rule**: Unknown email addresses generate an audit log entry (`LOGIN_FAILED`) and return HTTP `401 Unauthorized`, but **do not increment any brute-force counter or trigger account lockout** to prevent denial-of-service enumeration attacks against system email addresses.

---

## 7. Audit Logging (`AuditService`)

Implemented in `com.hrm.authentication.service.AuditService` (`DD-D01-SVC-05`) per **NFR-D01-05**:

- **Events Tracked**: `LOGIN_SUCCESS`, `LOGIN_FAILED`, `LOGOUT`.
- **Structured JSON Format**:
  ```json
  {
    "timestamp": "2026-12-11T08:00:00Z",
    "level": "INFO",
    "traceId": "4a5b6c7d8e9f",
    "spanId": "1a2b3c4d",
    "logger": "com.hrm.authentication.service.AuditService",
    "message": "Authentication event: LOGIN_SUCCESS",
    "context": {
      "event": "LOGIN_SUCCESS",
      "accountId": "123e4567-e89b-12d3-a456-426614174000",
      "email": "admin@hrm.local",
      "requestId": "req-98765",
      "ip": "192.168.1.50",
      "userAgent": "Mozilla/5.0..."
    }
  }
  ```
- **Retention Policy**: Application logs retained for 30 days minimum (`NFR-D01-05`).
- **Secret Redaction**: Passwords, plain-text credentials, and JWT signing keys are strictly redacted from logs (`ai/rules/global/security-rules.md`).

---

## 8. Secret Management

- **Environment-Based Secret Injection**:
  - `JWT_SECRET`: Loaded from environment variable `JWT_SECRET` (local development via `.env` / docker-compose) or AWS Secrets Manager / Parameter Store (production).
  - `DB_PASSWORD`: Loaded from environment variable `DB_PASSWORD` (local) or AWS Secrets Manager (production).
- **Security Rule Enforcement**:
  - No secrets, API keys, passwords, or hashes are stored in source code, configuration files (`application.yml`), or build artifacts (`ai/rules/global/security-rules.md`).

---

## 9. CORS and Transport Security (NFR-D01-04)

- **Local Development**:
  - HTTP protocol allowed.
  - CORS allowlist: `http://localhost:5173`, `http://localhost:3000`.
- **Production Environment**:
  - HTTPS mandatory via ALB (Application Load Balancer) and CloudFront (`NFR-D01-04`).
  - TLS 1.2+ mandatory.
  - Secure cookies (`Secure`, `HttpOnly`, `SameSite=Strict`).
  - HSTS (HTTP Strict Transport Security) enabled.
  - Content Security Policy (CSP) headers enforced.

---

## 10. Manager Scope Blocked Register

Per `QA-D01-21` and `QA-D01-22`:
- Manager role authorization logic, data scope queries, and approval workflows are **BLOCKED** and excluded from D01 MVP security configuration.
- Attempted access by a Manager account (if seeded for testing) will evaluate to unauthorized (HTTP `403 Forbidden`).
