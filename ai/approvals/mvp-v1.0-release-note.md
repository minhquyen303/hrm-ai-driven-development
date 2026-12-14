# MVP V1.0 Release Note — HRM

**Date:** 2026-12-14 Asia/Tokyo  
**Release SHA (Image/Workflow):** 7d018d2a834db7810f8a3570bdbb6eb175f8eba7 (Merge PR #24)  
**ECR Image Tag:** 7d018d2a834db7810f8a3570bdbb6eb175f8eba7 (full SHA)  
**GitHub Workflow Run SHA:** Per-run SHA (CD workflow self-referencing check)  
**Status:** ✅ RELEASED — Security Cleanup CLOSED, Demo First Verified  
**Baseline:** WP3.3 Real CD Deploy Demo SUCCESS

---

## Release Summary

| Component | Status | Notes |
|-----------|--------|-------|
| **Security Cleanup** | ✅ CLOSED | All 3 actions complete |
| **Final Demo Login** | ✅ PASS | Verified via frontend proxy |
| **Runtime** | ✅ ACTIVE | compose.demo.yml, SPRING_PROFILES_ACTIVE=demo-legacy |
| **Encrypted Backup** | ✅ RETAINED | WP-B recovery evidence preserved |
| **SSM Port Forward** | ✅ ACTIVE | EC2 i-00f6f2048fad68aa4 |

---

## Security Cleanup — CLOSED (2026-12-14)

| Action | Target | Status | Evidence |
|--------|--------|--------|----------|
| 1. Rotate Manager password | SSM `/hrm/demo/DEMO_MANAGER_PASSWORD` | ✅ COMPLETE | BCrypt hash rotated; token_version invalidated |
| 2. Remove IAM inline policy | `HRMCredentialRotationTemporary` on `hrm-demo-user` | ✅ COMPLETE | Policy deleted via AWS Console |
| 3. Delete 3 seed params | `DEMO_ADMIN_PASSWORD`, `DEMO_MANAGER_PASSWORD`, `DEMO_EMPLOYEE_PASSWORD` | ✅ COMPLETE | All return `ParameterNotFound` |

**Retained (No Action):**
- SSM Port Forward (EC2 i-00f6f2048fad68aa4)
- Encrypted backup `/opt/hrm/backups/wp-b/wpb-20261214-01/source.pgdump.cms`
- JWT_SECRET (`/hrm/demo/jwt_secret`)
- DB_PASSWORD (`/hrm/demo/db_password`)
- Runtime config (compose.demo.yml, SPRING_PROFILES_ACTIVE=demo-legacy)
- Flyway Legacy V1 history (checksum -1621213858)

---

## Deployment Configuration (Current)

| Parameter | Value |
|-----------|-------|
| **Release SHA (Merge Commit)** | 7d018d2a834db7810f8a3570bdbb6eb175f8eba7 |
| **ECR Backend Image Tag** | `7d018d2a834db7810f8a3570bdbb6eb175f8eba7` (full SHA) |
| **ECR Frontend Image Tag** | `7d018d2a834db7810f8a3570bdbb6eb175f8eba7` (full SHA) |
| **CD Workflow Run SHA** | Per-run SHA (self-referencing check: deploy SHA ≠ workflow run SHA) |
| **Spring Profile** | `demo-legacy` |
| **Demo Seed** | `DEMO_ACCOUNTS_ENABLED=false` (OFF) |
| **DB Migration** | demo-legacy V1-V4 (legacy V1 checksum -1621213858) |
| **Health Endpoint** | `/api/health` → 200 OK |
| **Frontend Proxy** | `127.0.0.1:80` → backend:8080 |
| **Password Storage** | BCrypt hash in DB (accounts table); SSM holds only plaintext for seed init |

---

## Security Controls Verified (WP3.3)

| Control | Implementation | Status |
|---------|----------------|--------|
| JWT_SECRET mandatory | `${JWT_SECRET}` no default | ✅ PASS |
| Demo seed opt-in + env passwords | `DEMO_ACCOUNTS_ENABLED=false` default | ✅ PASS |
| Preserve-existing on restart | DemoSeedService early return | ✅ PASS |
| Rate limiting (10 req/min/IP) | Bucket4j on `/api/auth/login` (implemented in code) | ✅ PASS |
| Trusted proxy (IP spoofing) | Tomcat RemoteIpValve + internal-proxies | ✅ PASS |
| Security headers | HSTS, X-Content-Type-Options, X-Frame-Options, Cache-Control | ✅ PASS |
| DB password rotation (WP-A) | `\password` via stdin, SSM v3 reuse | ✅ PASS |
| JWT secret rotation (WP-A) | boto3 on EC2 instance role | ✅ PASS |
| Database recovery (WP-B) | Encrypted backup, isolated restore, forward migrations | ✅ PASS |
| CI/CD Pipeline | GitHub Actions: CI, Build&Push, CD (real execution verified M7.3 WP2) | ✅ PASS |

---

## PENDING Items (Out of Scope for MVP V1.0 — Post-MVP Tracking)

| ID | Item | Reason | Target |
|----|------|--------|--------|
| **P-01** | Manager AuthZ — data scope (QA-D01-21) | Default deny undefined access | Post-MVP |
| **P-02** | Manager AuthZ — request approval (QA-D01-22) | Default deny undefined access | Post-MVP |
| **P-03** | Anti-enumeration (same 401 unknown/wrong) | Acceptable for demo; blocks public deploy | Post-MVP |
| **P-04** | HTTPS/TLS termination | Local HTTP only; required for production | Post-MVP |
| **P-05** | AWS Secrets Manager integration | Local SSM only; required for production | Post-MVP |
| **P-06** | Email verification / notification | Not implemented; required for production | Post-MVP |
| **P-07** | CORS policy hardening | Current: permissive for demo; restrict for production | Post-MVP |
| **P-08** | AWS deployment design (CloudFormation) | Not created | M8+ |
| **P-09** | Testcontainers integration config | Deferred to Test phase | M8+ |
| **P-10** | Frontend integration/E2E tests | Frontend not started in CI | M8+ |

> **Note:** Rate limiting (Bucket4j) and CI/CD pipeline (GitHub Actions CI, Build&Push, CD) are **IMPLEMENTED and VERIFIED** in MVP V1.0 — not pending.

---

## Gate Status Summary

| Gate | Status | Evidence |
|------|--------|----------|
| WP-A DB/JWT Rotation | ✅ CLOSED | ai/approvals/wp-b-database-recovery-review-v0.1.md |
| WP-B Database Recovery | ✅ CLOSED | ai/approvals/wp-b-database-recovery-review-v0.1.md |
| Independent Code Review (WP-B) | ✅ PASS | 7/7 CORE findings |
| Human Approval (WP-B revisions) | ✅ APPROVED | ai/approvals/wp-b-database-recovery-review-v0.1.md |
| Release Gate WP-B | ✅ APPROVED | ai/approvals/release-gate-wp-b-v0.1.md |
| PR #24 CI | ✅ 3/3 PASS | Backend, Frontend, Docker |
| PR #24 Merge | ✅ DONE | Commit 7d018d2 |
| Build & Push | ✅ SUCCESS | Run 49189841999 |
| Real CD Release Gate | ✅ APPROVED | ai/approvals/release-gate-real-cd-v0.1.md |
| Security Review (WP3.3) | ✅ PASS | ai/approvals/security-review-7d018d2a834db7810f8a3570bdbb6eb175f8eba7.md |
| **Security Cleanup** | ✅ **CLOSED** | **This release** |

---

## Deployment Verification Checklist (Post-Release)

- [x] Backend `/api/health` → 200 OK
- [x] Frontend `/` → 200 OK
- [x] Reverse proxy `/api/health` → 200 OK
- [x] Demo login (when seed enabled) → JWT with token_version
- [x] Flyway validate/migrate → PASS (legacy V1 checksum verified)
- [x] No plaintext secrets in logs/artifacts
- [x] Encrypted backup retained
- [x] SSM Port Forward active

---

## Rollback Plan

| Scenario | Action |
|----------|--------|
| Backend health check fails | `docker compose -f compose.demo.yml down && docker compose -f compose.demo.yml up -d` |
| Flyway validation fails | No repair — stop; investigate from encrypted backup |
| Security issue detected | Rotate JWT_SECRET via `jwt_rotate.py`; rotate DB password via `\password` |

---

## Project Status — M0–M7 DONE

| Milestone | Status | Key Deliverables |
|-----------|--------|------------------|
| **M0** | ✅ DONE | Monorepo, Docker Compose, Health API, Native verification (18 tests PASS) |
| **M1** | ✅ DONE | Context, Rules, Templates, Workflow, Review standards (7-file set) |
| **M2** | ✅ DONE | ADK Runtime, Agent Core, 6 Approval Gates, Document Tool |
| **M3** | ✅ DONE | Human Approval Contract, save_document tool, E2E smoke (13 tests) |
| **M4** | ✅ DONE | code_tool, test_tool, FIX loop, Phase gates (13 tests) |
| **M5** | ✅ DONE | Login workflow design plan, Gate compliance (15 tests) |
| **M6** | ✅ DONE | ci_cd_tool (mock), Gate enforcement (16 tests) |
| **M7.1** | ✅ DONE | Real LLM integration (Gemini 3.5 Flash Lite, ADK) |
| **M7.2** | ✅ DONE | DD Design Finalization (7 artifacts), Backend/Frontend Login MVP compiles |
| **M7.3** | ✅ DONE | Real CI Integration (M7.3 WP2): CI 3/3 PASS, ci_cd_tool extended for real GitHub API |

**MVP V1.0 Scope:** D01 Authentication & Authorization (Login, Logout, JWT, Demo Seed, Rate Limiting, Trusted Proxy, Security Headers, DB/JWT Rotation, Database Recovery)

---

## Evidence Chain

| Artifact | Purpose |
|----------|---------|
| `ai/approvals/release-gate-real-cd-v0.1.md` | Real CD Release Gate + Security Approval |
| `ai/approvals/security-review-7d018d2a834db7810f8a3570bdbb6eb175f8eba7.md` | Security Review PASS |
| `ai/approvals/security-cleanup-mvp-v1.0-plan.md` | Security Cleanup Plan (CLOSED) |
| `ai/approvals/security-cleanup-mvp-v1.0-execution.md` | Security Cleanup Execution (CLOSED) |
| `ai/approvals/mvp-v1.0-release-note.md` | **This file — MVP V1.0 Release Note** |

---

## Sign-off

| Role | Name | Decision | Timestamp |
|------|------|----------|-----------|
| Project Owner | minhquyen303 | ✅ RELEASE | 2026-12-14 Asia/Tokyo |

---

**Recorded per Standard.** MVP V1.0 ready for release. PENDING items documented for post-MVP tracking. No self-approval.