# Detailed Design — D01 Authentication Components (Component Responsibility Table)

| Metadata | Value |
| --- | --- |
| Document ID | DD-D01-AUTH-COMPONENTS |
| Version | 1.0 |
| Status | **Reviewed** |
| Source | BD-D01-AUTH v0.2 (Human Approved unblocked scope), RD-D01-AUTH v0.1, OpenAPI Spec |
| Related Documents | [RD-D01-AUTH](../rd/rd-d01-auth.md), [BD-D01-AUTH](../design/bd-d01-auth.md), [OpenAPI Spec](../../backend/src/main/resources/openapi.yaml), [Technical Standard](../../shared/technical-standard.md) |
| Domain / Scope | D01 Login MVP — Unblocked Scope (Admin & Employee roles; Manager AuthZ BLOCKED per QA-D01-21/22) |
| Owner / Updated | SDLC Agent / 2026-12-12 Asia/Tokyo |
| **Creator Self-check (PHASE-DD-17)** | ✅ Completed — All 17 DD rules verified; 14 components with BD trace; Manager scope BLOCKED; QA-D01-23 Option A incorporated; Signed: SDLC Agent / 2026-12-12 Asia/Tokyo |

## 1. Introduction and Scope

This document defines the **Component Responsibility Table** for D01 Login MVP per `PHASE-DD-02` (Detailed Design Standard). It details backend controllers, services, repositories, entities, security filters/configurations, frontend components, state management, and storage mechanisms for the unblocked scope.

Manager authorization data scope query strategy (`QA-D01-21`) and Manager request approval logic (`QA-D01-22`) are explicitly **BLOCKED** and noted in the table below. QA-D01-23 Option A (unknown email: log only, no brute-force counter increment) is fully incorporated.

---

## 2. Component Responsibility Table (Backend, Security, Frontend)

| DD ID | Component Name | Layer / Type | Core Responsibility | Public Interface / Methods | Dependencies | BD Function ID | Source RD / AC / NFR / Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **DD-D01-CTRL-01** | `AuthController` | Backend (Web) | REST endpoints for authentication operations: login, get current user info, and logout. | `POST /api/auth/login`<br>`GET /api/me`<br>`POST /api/auth/logout` | `AuthService`, `JwtService` | BD-D01-FN-01<br>BD-D01-FN-02<br>BD-D01-FN-03 | RD-D01-AUTH UC-01, AC-01 to AC-06, NFR-01 |
| **DD-D01-SVC-01** | `AuthService` | Backend (Service) | Core login business logic: credential validation, brute-force checks, JWT generation, and audit logging. | `login(email, password, ip, userAgent)`<br>`logout(token)` | `AccountRepository`, `BruteForceService`, `JwtService`, `AuditService` | BD-D01-FN-01<br>BD-D01-FN-03 | RD-D01-AUTH UC-01, AC-01, AC-02, AC-03 |
| **DD-D01-SVC-02** | `JwtService` | Backend (Service) | JWT creation and validation (HS256, 30-min TTL, `tokenVersion` verification against account state). | `createToken(AccountEntity)`<br>`validateToken(String)`<br>`extractClaims(String)` | `SecurityConfig` (secret key) | BD-D01-FN-01<br>BD-D01-FN-02<br>BD-D01-FN-05 | RD-D01-AUTH NFR-02, AC-02, AC-05 |
| **DD-D01-SVC-03** | `BruteForceService` | Backend (Service) | Track failed login attempts, enforce 5 attempts / 15-minute lockout, reset on success. Implements **QA-D01-23 Option A**: unknown email logs failure only with NO counter increment. | `recordFailure(email, boolean knownAccount)`<br>`resetCounter(email)`<br>`isLocked(email)` | `AccountRepository` | BD-D01-FN-01 | RD-D01-AUTH AC-03, QA-D01-23 Option A |
| **DD-D01-SVC-04** | `AuthorizationService` | Backend (Service) | Enforce RBAC and Data Scope. Admin = global access, Employee = self access only. **Manager role BLOCKED** per QA-D01-21/22. | `authorize(accountId, resource, action)`<br>`getDataScopeFilter(accountId)` | `AccountRepository`, `EmployeeRepository` (D02 cross-domain interface) | BD-D01-FN-04 (partial) | RD-D01-AUTH AC-04, QA-D01-21/22 (BLOCKED) |
| **DD-D01-SVC-05** | `AuditService` | Backend (Service) | Structured audit logging for authentication events (`LOGIN_SUCCESS`, `LOGIN_FAILED`, `LOGOUT`). | `log(event, accountId, email, requestId, ip, userAgent)` | `AuditLogRepository` | BD-D01-FN-01<br>BD-D01-FN-03 | RD-D01-AUTH NFR-03, AC-06 |
| **DD-D01-SVC-06** | `DemoSeedService` | Backend (Service) | Upsert 3 demo accounts (Admin, Employee, Manager/Locked test cases) from environment variables on startup. | `seed()` | `AccountRepository`, `PasswordEncoder` | BD-D01-FN-07 | RD-D01-AUTH NFR-04, AC-07 |
| **DD-D01-REPO-01** | `AccountRepository` | Backend (Data) | Spring Data JPA repository for `AccountEntity` persistence and retrieval. | `findByEmail(String)`<br>`save(AccountEntity)`<br>`findById(Long)` | Spring Data JPA, PostgreSQL | BD-D01-FN-01<br>BD-D01-FN-02<br>BD-D01-FN-05<br>BD-D01-FN-07 | RD-D01-AUTH Data Specification |
| **DD-D01-ENT-01** | `AccountEntity` | Backend (Entity) | JPA `@Entity` mapping the `accounts` table. Includes optimistic locking via `@Version` on `tokenVersion`. | Fields: `id`, `email`, `passwordHash`, `role`, `status`, `tokenVersion`, `failedLoginCount`, `failedLoginWindowStart`, `lockedUntil`, `lastLoginAt`, `createdAt`, `updatedAt` | JPA / Hibernate | BD Sec 7 | RD-D01-AUTH Schema & Constraints |
| **DD-D01-FILTER-01** | `JwtAuthenticationFilter` | Security (Filter) | Spring Security `OncePerRequestFilter`: extracts Bearer token from header, validates via `JwtService`, sets `SecurityContext`. | `doFilterInternal(HttpServletRequest, HttpServletResponse, FilterChain)` | `JwtService` | BD-D01-FN-02<br>BD-D01-FN-04 | RD-D01-AUTH AC-02, AC-05 |
| **DD-D01-CONF-01** | `SecurityConfig` | Security (Config) | Spring Security configuration: permits `/api/auth/login` and `/api/health`, requires authentication for all other endpoints; registers JWT filter; enables CORS; disables CSRF for stateless REST. | Spring Security FilterChain bean definition | `JwtAuthenticationFilter`, CorsConfigurationSource | BD-D01-FN-06 | RD-D01-AUTH NFR-02, NFR-05 |
| **DD-D01-FE-01** | `LoginPage` | Frontend (Component) | React TS UI component for login: email/password input form, validation (email format, password length 12-72 chars), submit trigger to `AuthContext.login`, and error display. | Props: `none`<br>State: `form`, `error`, `loading`<br>Events: `onSubmit` | `AuthContext`, React Hook Form / MUI | BD-D01-FN-01 (Screen) | RD-D01-AUTH UI Spec, AC-01 |
| **DD-D01-FE-02** | `AuthContext` | Frontend (Context) | React Context managing authentication state: token in memory, login/logout actions, `isAuthenticated` status, current account metadata. | `login(email, password)`<br>`logout()`<br>`getToken()`<br>`isAuthenticated` | `TokenStorage`, Axios API client | BD-D01-FN-01<br>BD-D01-FN-02<br>BD-D01-FN-03 | RD-D01-AUTH FE State Management |
| **DD-D01-FE-03** | `TokenStorage` | Frontend (Storage) | Secure in-memory token storage (no `localStorage` or `sessionStorage` per security requirements). | `getToken()` / `setToken(token)` / `clearToken()` | Closure / React State / Memory | BD-D01-FN-01<br>BD-D01-FN-03 | RD-D01-AUTH NFR-02 Security |

---

## 3. Manager Scope Status (Blocked Register)

Per QA-D01-21 and QA-D01-22, Manager data scope query strategy and Manager request approval logic are **BLOCKED** and excluded from the D01 MVP implementation scope.

| Blocked Item | Reference | Impact / Action |
| --- | --- | --- |
| Manager Data Scope Query Strategy | QA-D01-21 | AuthorizationService for Manager role is deferred to a future change request / D02 domain integration. |
| Manager Request Approval Logic | QA-D01-22 | Excluded from D01 MVP. Only Admin (global) and Employee (self) data scopes are active. |

---

## 4. Traceability Matrix Summary

| DD Component ID | BD Function ID | RD Requirement / AC ID | Status |
| --- | --- | --- | --- |
| DD-D01-CTRL-01 | BD-D01-FN-01, FN-02, FN-03 | RD-D01-AUTH UC-01, AC-01..06 | Approved (Unblocked) |
| DD-D01-SVC-01 | BD-D01-FN-01, FN-03 | RD-D01-AUTH AC-01, AC-03 | Approved (Unblocked) |
| DD-D01-SVC-02 | BD-D01-FN-01, FN-02, FN-05 | RD-D01-AUTH AC-02, NFR-02 | Approved (Unblocked) |
| DD-D01-SVC-03 | BD-D01-FN-01 | RD-D01-AUTH AC-03, QA-D01-23 (Option A) | Approved (Unblocked) |
| DD-D01-SVC-04 | BD-D01-FN-04 (partial) | RD-D01-AUTH AC-04 | **BLOCKED** (Manager scope QA-D01-21/22) |
| DD-D01-SVC-05 | BD-D01-FN-01, FN-03 | RD-D01-AUTH NFR-03, AC-06 | Approved (Unblocked) |
| DD-D01-SVC-06 | BD-D01-FN-07 | RD-D01-AUTH NFR-04, AC-07 | Approved (Unblocked) |
| DD-D01-REPO-01 | BD-D01-FN-01..07 | RD-D01-AUTH Data Spec | Approved (Unblocked) |
| DD-D01-ENT-01 | BD Sec 7 | RD-D01-AUTH Schema | Approved (Unblocked) |
| DD-D01-FILTER-01 | BD-D01-FN-02, FN-04 | RD-D01-AUTH AC-02, AC-05 | Approved (Unblocked) |
| DD-D01-CONF-01 | BD-D01-FN-06 | RD-D01-AUTH NFR-02, NFR-05 | Approved (Unblocked) |
| DD-D01-FE-01 | BD-D01-FN-01 | RD-D01-AUTH UI / AC-01 | Approved (Unblocked) |
| DD-D01-FE-02 | BD-D01-FN-01..03 | RD-D01-AUTH FE State | Approved (Unblocked) |
| DD-D01-FE-03 | BD-D01-FN-01, FN-03 | RD-D01-AUTH NFR-02 | Approved (Unblocked) |
