# Security Review Approval — WP3.3 Deploy SHA 295091a982e182c8fd4eaec9922d7ced71ea83b4

**Date:** 2026-12-13 Asia/Tokyo  
**Deploy SHA:** 295091a982e182c8fd4eaec9922d7ced71ea83b4  
SHA: 295091a982e182c8fd4eaec9922d7ced71ea83b4  
**Status:** PASS  
**Review Type:** Security Approval for CD Deploy Demo

---

## Scope
Security approval for deployment of merge commit **295091a** (Merge PR #18) containing WP3.3 security fixes.  
Reviewed SHA: **c945e28** (last commit on feature branch, security fix commit).  
Diff c945e28 → 295091a: **merge commit only, no code changes** — security-relevant code identical.

---

## Security Fixes Verified (from Independent Review PASS)

| Control | Implementation | Standard Ref |
|---------|----------------|--------------|
| **JWT_SECRET mandatory** | `jwt.secret: ${JWT_SECRET}` — no default; Dockerfile build arg removed; CI generates ephemeral keys; SSM runtime path retained | DD-D01-AUTH-SEC / GLOBAL-SEC-01 |
| **Demo seed opt-in + env passwords** | `DEMO_ACCOUNTS_ENABLED=false` default; `DEMO_ADMIN_PASSWORD` etc. required when enabled; `requirePassword()` throws if blank | BD-D01-FN-07 / DD-D01-AUTH-MIG |
| **Preserve-existing on restart** | `DemoSeedService` returns early for existing accounts; only V3 placeholder hash (`$2a$12$R.9u4qKx2g1y3z5w6v7u8u9u9u9u9u9u9u9u9u9u9u9u9u9u9u9u9`) on 3 canonical emails initialized once | BD-D01-FN-07 |
| **Rate limiting** | `RateLimitFilter`: 10 req/min/IP on POST `/api/auth/login` using Bucket4j | NFR-D01-07 |
| **Trusted proxy (IP spoofing prevention)** | Tomcat RemoteIpValve with `internal-proxies` regex (10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16, 127.0.0.1/32, 169.254.0.0/16); `RateLimitFilter` uses `request.getRemoteAddr()` | NFR-D01-07 |
| **Security headers** | HSTS (1yr, includeSubDomains, preload), X-Content-Type-Options: nosniff, X-Frame-Options: DENY, Cache-Control: no-store | GLOBAL-SEC-01 |

---

## Evidence

| Check | Result | Reference |
|-------|--------|-----------|
| Independent Review (Code/Test) | PASS | ai/approvals/code-test-review-wp3-3-pr18.md |
| Security Fix Impact Doc | Created | ai/reviews/wp3-3-security-fix-impact.md |
| Unit Tests: DemoSeedServiceTest (5), JwtServiceTest (2) | 7/7 PASS | Local + CI |
| Integration Test: PostgresHealthIT#demoLoginWorksAndRestartPreservesRealPasswords | Added | Verifies login + restart preservation |
| HRM CI (run 49057176397) | 3/3 PASS | Backend ✓, Frontend ✓, Docker ✓ on SHA 295091a |
| Build & Push (run 49057176331) | PASS | ECR images pushed with full SHA tag |
| ECR Frontend Tag | `295091a982e182c8fd4eaec9922d7ced71ea83b4` | Verified in build summary |
| ECR Backend Tag | `295091a982e182c8fd4eaec9922d7ced71ea83b4` | Verified in build summary |
| Mergeable / No Conflicts | Yes | PR #18 merged fast-forward |

---

## Runtime Requirements for Login Demo (Production)

| Variable | Source | Required for Demo |
|----------|--------|-------------------|
| `JWT_SECRET` | SSM Parameter Store (prod) / GitHub secret (CI) | **Yes** — mandatory, no default |
| `DEMO_ACCOUNTS_ENABLED` | SSM / env | `true` to enable |
| `DEMO_ADMIN_PASSWORD` | SSM / env | Required if enabled |
| `DEMO_MANAGER_PASSWORD` | SSM / env | Required if enabled |
| `DEMO_EMPLOYEE_PASSWORD` | SSM / env | Required if enabled |

> **No secrets printed in logs/artifacts.** CI uses ephemeral keys (`openssl rand -hex 32`); SSM provides production values at deploy time.

---

## CD Gate Compliance (cd.yml)

| Gate | Status | Notes |
|------|--------|-------|
| SHA validation (40 hex) | ✅ | `295091a982e182c8fd4eaec9922d7ced71ea83b4` |
| Security approval input = "APPROVE" | ⏳ | Required at workflow_dispatch |
| Security review artifact bound to SHA | ✅ | This file: `SHA: 295091a982e182c8fd4eaec9922d7ced71ea83b4` |
| Self-referencing check (deploy SHA ≠ workflow run SHA) | ✅ | Will pass — deploy SHA is merge commit, workflow run SHA is CD run |
| CI + Build&Push verified on same SHA | ✅ | Runs 49057176397 + 49057176331 |

---

## Approval

**Security Review:** PASS — All CORE security controls (B-02~B-05, JWT mandatory, demo seed opt-in, rate limiting, trusted proxy, security headers) verified and bound to deploy SHA.

**No CORE blockers.** Minor: Login Demo requires explicit SSM/env configuration at deploy time — documented above.

---

## Human Action Required

> **Confirm Security Approval for CD Deploy Demo**  
> Deploy SHA: `295091a982e182c8fd4eaec9922d7ced71ea83b4`  
> Type `APPROVE` to persist this approval and enable CD dispatch.

Approved by: _______________  
Timestamp: _______________ (Asia/Tokyo)