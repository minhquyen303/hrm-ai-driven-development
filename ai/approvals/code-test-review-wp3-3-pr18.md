# Code/Test Review Approval — WP3.3 PR #18

**Date:** 2026-12-13 Asia/Tokyo  
**PR:** #18  
**HEAD:** c945e288a1f6a35b1cfd38cd40cc2229756f5d8c  
**Base:** main  
**Status:** APPROVED

---

## Review Scope
Targeted Independent Review of security fixes from approval SHA 50009af to HEAD c945e28:

- JWT_SECRET mandatory at runtime (no fallback default)
- Demo accounts: opt-in (`DEMO_ACCOUNTS_ENABLED=false` default), env passwords required, preserve-existing on restart
- V3 placeholder hash only for 3 canonical demo emails, one-time init
- RateLimitFilter: 10 req/min/IP on POST /api/auth/login
- Trusted proxy config (Tomcat RemoteIpValve) — prevents IP spoofing
- Security headers: HSTS, X-Content-Type-Options, X-Frame-Options, Cache-Control
- CD workflow: SHA validation (40 hex), security_approval="APPROVE" required, self-referencing check, security review artifact bound to SHA

---

## Evidence

| Check | Result | Reference |
|-------|--------|-----------|
| Diff 50009af..c945e28 | Reviewed | 17 files, +491/-74 (excl. .venv) |
| Unit tests: DemoSeedServiceTest (5), JwtServiceTest (2) | 7/7 PASS | Local `mvnw -Dtest=DemoSeedServiceTest,JwtServiceTest` |
| Integration test: PostgresHealthIT#demoLoginWorksAndRestartPreservesRealPasswords | Added | Verifies login + restart preserves real passwords |
| CI HRM CI run 49009958293 | 3/3 PASS | Backend CI ✓, Frontend CI ✓, Docker CI ✓ on HEAD c945e28 |
| Security impact doc | Created | ai/reviews/wp3-3-security-fix-impact.md |
| Mergeable | Yes | PR #18 state: OPEN, mergeable: MERGEABLE |

---

## Approval

**Code Review:** PASS — No CORE blockers. Security controls correctly implemented per DD-D01-AUTH-SEC, BD-D01-FN-07, NFR-D01-07.

**Test Review:** PASS — Unit tests cover secret rejection, token round-trip, seed OFF/missing-password/create/preserve-existing, V3 placeholder initialization. Integration test verifies demo login and restart preservation.

**Minor (PENDING):** Integration test requires PostgreSQL (CI-only execution) — acceptable for this scope.

---

## Human Confirmation

> APPROVE Code/Test Review PASS — PR #18, HEAD c945e288a1f6a35b1cfd38cd40cc2229756f5d8c.

Approved by: Project Owner  
Timestamp: 2026-12-13 Asia/Tokyo

---

## Merge Gates (Standard)

- [x] Independent Review PASS (this document)
- [x] Human Approval of exact revision (above)
- [x] CI 3/3 PASS on HEAD (run 49009958293)
- [x] Mergeable (no conflicts)
- [ ] **Human merges PR #18** → verify main SHA + CI/ECR
- [ ] CD remains disabled (workflow_dispatch only, requires security_approval=APPROVE)

**STOP before CD.** CD Deploy Demo requires manual workflow_dispatch with SHA + security_approval=APPROVE after merge verification.