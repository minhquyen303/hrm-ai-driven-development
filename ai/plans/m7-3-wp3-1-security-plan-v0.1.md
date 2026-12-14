# M7.3 WP3.1 — Security Preparation Plan

**Status**: Draft  
**Date**: 2026-12-13 Asia/Tokyo  
**Baseline**: M7.3 WP2 COMPLETE (Real CI Execution PASS)

---

## 1. Current Security State (from DD-D01-AUTH-SECURITY v1.0 + Code)

| Security Control | Status | Evidence |
|---|---|---|
| **JWT (HS256, 30min, token_version)** | ✅ Implemented | `JwtService`, `JwtAuthenticationFilter` |
| **Brute-force Lockout (5/15min)** | ✅ Implemented | `BruteForceService`, `AuthService` |
| **QA-D01-23 Option A (Anti-enumeration)** | ✅ Implemented | Unknown email → 401, no counter |
| **Audit Logging (JSON, 3 events)** | ✅ Implemented | `AuditService`, `AuditLogEntity` |
| **Secrets Externalized (env/AWS)** | ✅ Implemented | `application.yml` uses `${JWT_SECRET}`, `${DB_PASSWORD}` |
| **CORS (local dev)** | ✅ Implemented | `SecurityConfiguration.corsConfigurationSource()` |
| **Authorization (Admin/Employee)** | ✅ Implemented | `AuthorizationService` |
| **Security Headers** | ⚠️ Documented only | DD §4, §9 — NOT in `SecurityConfiguration` |
| **Rate Limiting (Bucket4j)** | ❌ Missing | DD §6 specifies 10/min/IP — NOT implemented |
| **HTTPS/TLS Production** | ⚠️ Documented only | DD §9 — Local HTTP only |

---

## 2. Blocker Analysis (from Project Status)

| Blocker | Impact | Category |
|---|---|---|
| **Bucket4j rate limiting** | Blocks public deploy | CORE |
| **Security headers (CSP, HSTS, etc.)** | Blocks public deploy | CORE |
| **HTTPS/TLS termination** | Blocks public deploy | CORE |
| **AWS Secrets Manager** | Blocks production | PENDING (deferred) |

---

## 3. WP3.1 Scope (CORE Only — Per Constraints)

| Task | Action | Files |
|---|---|---|
| **1. Rate Limiting** | Add Bucket4j filter for `POST /api/auth/login` (10 req/min/IP) | `pom.xml`, `SecurityConfiguration.java`, new `RateLimitFilter.java` |
| **2. Security Headers** | Add headers per DD §4, §9 to `SecurityFilterChain` | `SecurityConfiguration.java` |
| **3. Verify Anti-Enumeration** | Confirm same 401 for unknown email/wrong password (QA-D01-23 Option A) | Test only — already implemented |
| **4. Verify Secrets** | Confirm no hardcoded secrets in code/config | Audit only — already externalized |
| **5. HTTPS/TLS Readiness** | Document production requirements (ALB, TLS 1.2+, secure cookies) | Update `project-status.md` |

**Out of Scope (PENDING per Standard):**
- AWS Secrets Manager integration (deferred to deployment design)
- Full production TLS/ALB setup (requires AWS resources)
- Manager AuthZ scope (QA-D01-21/22 PENDING)

---

## 4. Implementation Approach

- **Bucket4j**: Add `bucket4j-core` + `bucket4j-spring-boot3-starter` to `pom.xml`
- **RateLimitFilter**: `OncePerRequestFilter` before JWT filter, keyed by client IP
- **Security Headers**: Add `headers()` config to `SecurityFilterChain`
- **Testing**: Extend `PostgresHealthIT` or add `SecurityIT` for rate limit + headers verification
- **No Breaking Changes**: Keep JWT, auth, lockout, audit as-is

---

## 5. Acceptance Criteria

| Criterion | Verification |
|---|---|
| Bucket4j dependency added | `mvn dependency:tree` shows bucket4j |
| `/api/auth/login` rate limited to 10/min/IP | Integration test: 11th request → 429 |
| Security headers present on responses | Integration test: check headers |
| Anti-enumeration verified | 401 for both unknown email and wrong password |
| No hardcoded secrets | `grep -r "secret\|password" --include="*.java" --include="*.yml" backend/src/main` |
| Build + tests PASS | `mvn verify -Pintegration` |
| project-status.md updated | New section for M7.3 WP3.1 |

---

## 6. Gates & Approvals

- **Design Review**: N/A (CORE fixes only, no new DD artifacts)
- **Code Review**: Required before CI/CD gate
- **Human Approval**: Required for Code → Test gate (existing blocker)
- **No CI/CD Trigger**: This work stops at Code Review gate

---

## 7. Rollback Strategy

- Revert `pom.xml` dependency additions
- Revert `SecurityConfiguration.java` changes
- Delete `RateLimitFilter.java`
- All changes isolated to security config layer

---

## 8. Constraints Honored

- ✅ CORE only — No audit/refactor of M0-M7.3
- ✅ Reuse existing libraries (Bucket4j, Spring Security headers)
- ✅ Keep JWT, authorization, lockout, audit as-is
- ✅ No hardcoded/logged secrets
- ✅ Test within scope of changes
- ✅ Keep approval gates mandatory
- ✅ No push/merge/deploy/AWS provisioning
- ✅ Non-blocking → PENDING, Blockers for public deploy → BLOCKED
- ✅ Update project-status.md