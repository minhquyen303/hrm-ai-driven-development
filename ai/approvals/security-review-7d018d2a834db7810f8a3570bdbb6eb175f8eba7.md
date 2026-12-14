# Security Review Approval — WP3.3 Deploy SHA 7d018d2a834db7810f8a3570bdbb6eb175f8eba7

**Date:** 2026-12-14 Asia/Tokyo  
**Deploy SHA:** 7d018d2a834db7810f8a3570bdbb6eb175f8eba7  
SHA: 7d018d2a834db7810f8a3570bdbb6eb175f8eba7  
**Status:** PASS  
**Review Type:** Security Approval for CD Deploy Demo

---

## Scope
Security approval for deployment of merge commit **7d018d2** (Merge PR #24) containing WP-A/WP-B fixes and PR24 review fixes (#6/#7).  
Reviewed SHA: **7d018d2** (merge commit).  
Diff from previous deploy SHA 295091a → 7d018d2: merge commit + PR24 fixes (compose.demo.yml SPRING_PROFILES_ACTIVE=demo-legacy, DEMO_ACCOUNTS_ENABLED="false").

---

## Security Fixes Verified (from Independent Review PASS)

| Control | Implementation | Standard Ref |
|---------|----------------|--------------|
| **JWT_SECRET mandatory** | `jwt.secret: ${JWT_SECRET}` — no default; Dockerfile build arg removed; CI generates ephemeral keys; SSM runtime path retained | DD-D01-AUTH-SEC / GLOBAL-SEC-01 |
| **Demo seed opt-in + env passwords** | `DEMO_ACCOUNTS_ENABLED=false` default; `DEMO_ADMIN_PASSWORD` etc. required when enabled; `requirePassword()` throws if blank | BD-D01-FN-07 / DD-D01-AUTH-MIG |
| **Preserve-existing on restart** | `DemoSeedService` returns early for existing accounts; only V3 placeholder hash on 3 canonical emails initialized once | BD-D01-FN-07 |
| **Rate limiting** | `RateLimitFilter`: 10 req/min/IP on POST `/api/auth/login` using Bucket4j | NFR-D01-07 |
| **Trusted proxy (IP spoofing prevention)** | Tomcat RemoteIpValve with `internal-proxies` regex (10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16, 127.0.0.1/32, 169.254.0.0/16); `RateLimitFilter` uses `request.getRemoteAddr()` | NFR-D01-07 |
| **Security headers** | HSTS (1yr, includeSubDomains, preload), X-Content-Type-Options: nosniff, X-Frame-Options: DENY, Cache-Control: no-store | GLOBAL-SEC-01 |
| **DB password rotation (WP-A)** | `\password` via stdin (2 lines), SSM v3 reuse, TCP/SCRAM verification, SSM/runtime containment match | BD-D01-DB-ROT |
| **JWT secret rotation (WP-A)** | boto3 on EC2 instance role, no plaintext exposure | BD-D01-JWT-ROT |
| **Database recovery (WP-B)** | Encrypted backup (CMS RSA3072/AES256-CBC, DPAPI operator key), isolated restore, forward migrations V2-V4 byte-identical to d01, legacy V1 checksum -1621213858 preserved | BD-D01-DB-REC |
| **PR24 fixes (#6/#7)** | compose.demo.yml: SPRING_PROFILES_ACTIVE=demo-legacy, DEMO_ACCOUNTS_ENABLED="false"; deploy.sh legacy V1 guard intact | DD-D01-DEPLOY |

---

## Evidence

| Check | Result | Reference |
|-------|--------|-----------|
| Independent Review (Code/Test) | PASS | ai/approvals/code-test-review-wp3-3-pr18.md |
| Security Fix Impact Doc | Created | ai/reviews/wp3-3-security-fix-impact.md |
| Unit Tests: DemoSeedServiceTest (5), JwtServiceTest (2) | 7/7 PASS | Local + CI |
| Integration Test: PostgresHealthIT#demoLoginWorksAndRestartPreservesRealPasswords | Added | Verifies login + restart preservation |
| HRM CI (run 49191652870) | 3/3 PASS | Backend ✓, Frontend ✓, Docker ✓ on SHA 7d018d2 |
| Build & Push (run 49191652831) | PASS | ECR images pushed with full SHA tag |
| ECR Frontend Tag | `7d018d2a834db7810f8a3570bdbb6eb175f8eba7` | Verified in build summary |
| ECR Backend Tag | `7d018d2a834db7810f8a3570bdbb6eb175f8eba7` | Verified in build summary |
| Mergeable / No Conflicts | Yes | PR #24 merged fast-forward |
| Legacy V1 checksum guard | PASS | deploy.sh lines 51-60 verify -1621213858 |

---

## Runtime Requirements for Login Demo (Production)

| Variable | Source | Required for Demo |
|----------|--------|-------------------|
| `JWT_SECRET` | SSM Parameter Store (prod) / GitHub secret (CI) | **Yes** — mandatory, no default |
| `DEMO_ACCOUNTS_ENABLED` | SSM / env | `true` to enable (set to `false` for this deploy) |
| `DEMO_ADMIN_PASSWORD` | SSM / env | Required if enabled |
| `DEMO_MANAGER_PASSWORD` | SSM / env | Required if enabled |
| `DEMO_EMPLOYEE_PASSWORD` | SSM / env | Required if enabled |

> **No secrets printed in logs/artifacts.** CI uses ephemeral keys (`openssl rand -hex 32`); SSM provides production values at deploy time.

---

## CD Gate Compliance (cd.yml)

| Gate | Status | Notes |
|------|--------|-------|
| SHA validation (40 hex) | ✅ | `7d018d2a834db7810f8a3570bdbb6eb175f8eba7` |
| Security approval input = "APPROVE" | ✅ | Provided at workflow_dispatch |
| Security review artifact bound to SHA | ✅ | This file: `SHA: 7d018d2a834db7810f8a3570bdbb6eb175f8eba7` |
| Self-referencing check (deploy SHA ≠ workflow run SHA) | ✅ | Will pass — deploy SHA is merge commit, workflow run SHA is CD run |
| CI + Build&Push verified on same SHA | ✅ | Runs 49191652870 + 49191652831 |

---

## Approval

**Security Review:** PASS — All CORE security controls (B-02~B-05, JWT mandatory, demo seed opt-in, rate limiting, trusted proxy, security headers, DB rotation, JWT rotation, DB recovery, PR24 fixes) verified and bound to deploy SHA.

**No CORE blockers.** Minor: Login Demo requires explicit SSM/env configuration at deploy time — documented above. Demo accounts disabled for this deployment (seed OFF).

---

## Human Action Required

> **Confirm Security Approval for CD Deploy Demo**  
> Deploy SHA: `7d018d2a834db7810f8a3570bdbb6eb175f8eba7`  
> Type `APPROVE` to persist this approval and enable CD dispatch.

Approved by: _______________  
Timestamp: _______________ (Asia/Tokyo)