# Project Status — HRM

| Metadata | Giá trị |
|---|---|
| Document ID | CTX-PROJECT-STATUS |
| Version | 1.0 |
| Status | **Approved** |
| Source | Repository state (git, file system); D01 artifact approval records; Skeleton verification reports; Implementation records |
| Related Documents | project-overview.md, business-context.md, architecture.md, tech-stack.md, decision-log.md, domains/d01-auth-context.md, ai/reviews/, tests/integration/ |

---

## 1. Overall Project State

| Aspect | Status | Evidence |
|---|---|---|
| **Project Phase** | Phase 0: Context & Skeleton Complete → D01 BD Review Pending → D02–D05 Requirement Phase Not Started | Git history, artifact statuses |
| **Repository** | Initialized (main branch), monorepo structure in place | `git log --oneline -1` → `5d43647 Initial commit` |
| **Context Files** | 11/14 created (3 pre-existing kept) | This directory listing |
| **Skeleton Implementation** | **Completed & Verified** (native runtime) | `tests/integration/skeleton-verification.md`: 18 automated tests PASS |
| **Docker Compose Verification** | **Blocked** (Windows reboot required for WSL2) | `Verify-Compose.ps1` requires Docker Desktop + WSL2 reboot |
| **CI/CD Pipeline** | Not created | `.github/workflows/` only `.gitkeep` |
| **AWS Resources** | None provisioned (design only) | `infra/cloudformation/` only `.gitkeep` |

---

## 2. Phase 0 Status (Foundation)

| Milestone | Status | Details |
|---|---|---|
| **Monorepo Structure** | ✅ Done | frontend/, backend/, docs/, ai/, infra/, tests/, .github/ |
| **Backend Scaffold** | ✅ Done | Spring Boot 3.5.16, Java 21, Maven Wrapper, Security (denyAll + health), Flyway V1, Actuator |
| **Frontend Scaffold** | ✅ Done | React 19.3.1, TS, Vite 8.4.1, Router, Vitest, Playwright, MUI pending |
| **Domain Module Placeholders** | ✅ Done | backend/modules/d01–d05, src/main/java/com/hrm/{authentication,employee,organization,leave,workflow}, frontend/src/modules/{authentication,employee,organization,leave,workflow} |
| **Docker Compose Local Env** | ✅ Done | PostgreSQL 17.12, backend, frontend nginx, named volume, healthchecks |
| **Environment Management** | ✅ Done | .env.example, Initialize-LocalEnvironment.ps1 (crypto password), Load-LocalEnvironment.ps1 |
| **Health API Contract** | ✅ Done | OpenAPI 3.0.3 at docs/api/health.openapi.yaml |
| **Verification (Native)** | ✅ PASS | 18 tests: build, lint, unit, integration, security, health, proxy |
| **Verification (Docker)** | ⏳ Blocked | Requires Windows reboot after WSL2 enable; not yet re-verified |
| **Documentation (Context)** | 🔄 In Progress | 11 files created/updated in this session |
| **Documentation (Rules)** | ✅ Done | ai/rules/ 10 files (all Pending Human Approval per HRM-RULES-v1) |

---

## 3. D01 Authentication & Authorization Status

| Artifact | Version | Status | Approval Evidence |
|---|---|---|---|
| **REQ-D01-AUTH** | 0.2 | ✅ **Approved** | Human Approval: Project Owner / 2026-12-06 Asia/Tokyo |
| **QA-D01-AUTH** | 0.2 | ✅ **Approved** | Human Approval: Project Owner / 2026-12-06 Asia/Tokyo |
| **PERM-D01-AUTH** | 0.1 | ✅ **Approved** | Human Approval: Project Owner / 2026-12-06 Asia/Tokyo |
| **RD-D01-AUTH** | 0.1 | ✅ **Approved** | Human Approval: Project Owner / 2026-12-06 Asia/Tokyo |
| **BD-D01-AUTH** | 0.2 | ⏳ **Pending Review** | Creator self-check done; Independent Review + Human Approval pending |
| **QA-D01-AUTH-BD (Addendum)** | 0.1 | 📝 **Draft** | 3 Open Q&A (QA-D01-21,22,23) blocking Manager scope details |

### 3.1 D01 Implementation Status

| Component | Status | Notes |
|---|---|---|
| Account Entity / Repository | ❌ Not Created | DD needed |
| Login Controller / Service | ❌ Not Created | DD needed |
| JWT Issue / Validate | ❌ Not Created | DD needed |
| Permission Evaluation Service | ❌ Not Created | DD needed (depends on QA-D01-21/22 resolution) |
| Brute-force Counter | ❌ Not Created | DD needed (depends on QA-D01-23 resolution) |
| Audit Logging | ❌ Not Created | DD needed |
| Demo Account Seeder | ❌ Not Created | DD needed |
| Flyway Migrations (D01) | ❌ Not Created | DD needed |
| OpenAPI Spec (D01) | ❌ Not Created | DD needed |
| Frontend Login Page | ❌ Not Created | BD screen proposal exists; DD needed |
| Frontend Auth Context / Token Mgmt | ❌ Not Created | DD needed |
| Integration Tests (D01) | ❌ Not Created | Test phase |

---

## 4. D02–D05 Domain Status

| Domain | Requirement | Q&A | RD | BD | DD | Code | Test |
|---|---|---|---|---|---|---|---|
| **D02 Employee** | ❌ Not Started | ❌ Not Started | ❌ Not Started | ❌ Not Started | ❌ Not Started | ❌ Not Started | ❌ Not Started |
| **D03 Organization** | ❌ Not Started | ❌ Not Started | ❌ Not Started | ❌ Not Started | ❌ Not Started | ❌ Not Started | ❌ Not Started |
| **D04 Leave** | ❌ Not Started | ❌ Not Started | ❌ Not Started | ❌ Not Started | ❌ Not Started | ❌ Not Started | ❌ Not Started |
| **D05 Workflow** | ❌ Not Started | ❌ Not Started | ❌ Not Started | ❌ Not Started | ❌ Not Started | ❌ Not Started | ❌ Not Started |

> **Note**: D02/D03 have partial cross-domain decisions from D01 Q&A (account_id FK, manager_employee_id FK) but no domain-owned artifacts.

---

## 5. Infrastructure & Deployment Status

| Component | Status | Details |
|---|---|---|
| **Local Docker Compose** | ✅ Defined | postgres, backend, frontend; loopback ports; named volume |
| **Local Verification Script** | ✅ Defined | Verify-Compose.ps1 (build, start, health, security, Flyway, volume persistence) |
| **GitHub Actions CI** | ❌ Not Created | .github/workflows/ empty |
| **CloudFormation Templates** | ❌ Not Created | infra/cloudformation/ empty |
| **AWS Account/Region** | ❌ Not Decided | Pending deployment design |
| **Secrets Management (Local)** | ✅ Defined | .env (gitignored), crypto-generated DB password |
| **Secrets Management (AWS)** | ❌ Not Designed | Secrets Manager planned |

---

## 6. Testing Status

| Test Layer | Framework | Status | Coverage |
|---|---|---|---|
| **Backend Unit** | JUnit + Mockito | ✅ Configured (spring-boot-starter-test) | HealthControllerTest PASS |
| **Backend Integration** | JUnit + Testcontainers (planned) | ✅ Configured (Maven profile `integration`) | PostgresHealthIT PASS (native) |
| **Frontend Unit/Component** | Vitest + Testing Library | ✅ Configured | HomePage.test.tsx, health.test.ts PASS |
| **Frontend E2E** | Playwright | ✅ Configured | health.spec.ts (Connected/Unavailable) |
| **Security Tests** | Spring Security Test | ✅ Configured | DenyAll + health permit verified |
| **Contract Tests** | (Planned) | ❌ Not Started | OpenAPI spec needed first |

---

## 7. Open Issues & Blockers

| ID | Issue | Impact | Owner | Target Resolution |
|---|---|---|---|---|
| **ISS-001** | Docker Compose verification blocked on Windows (WSL2 reboot required) | Cannot verify containerized local env | User | Reboot Windows, restart Docker Desktop, run Verify-Compose.ps1 |
| **ISS-002** | BD-D01-AUTH v0.2 Pending Independent Review + Human Approval | Blocks D01 DD phase | AI Reviewer / Project Owner | Schedule review |
| **ISS-003** | QA-D01-21: Manager "managed employees" definition unresolved | Blocks D01 AuthZ detail, D02/D03 scope | Project Owner / D02/D03 Owners | Human answer required |
| **ISS-004** | QA-D01-22: Manager request scope (assigned vs managed) unresolved | Blocks D01 AuthZ, D04/D05 approval flow | Project Owner / D04/D05 Owners | Human answer required |
| **ISS-005** | QA-D01-23: Unknown-email brute-force counter storage unresolved | Blocks D01 login implementation detail | Project Owner / Security Lead | Human answer required |
| **ISS-006** | MUI not yet installed in frontend | Blocks UI development for all domains | Frontend Team | `npm install @mui/material @emotion/react @emotion/styled` after version decision |
| **ISS-007** | HTTP client, state management libraries undecided | Blocks frontend DD for D01 | Frontend Team | Human decision (DEC-301,302,303) |
| **ISS-008** | No CI/CD pipeline | No automated quality gates | DevOps Team | GitHub Actions workflow design |
| **ISS-009** | No AWS deployment design | Cannot provision production | Architect | create-deployment-design skill + approval |

---

## 8. Next Confirmations Required (Priority Order)

| Priority | Item | Required For | Status |
|---|---|---|---|
| **P0** | ISS-001: Complete Docker verification | Local dev confidence | User action (reboot) |
| **P0** | ISS-002: BD-D01-AUTH Independent Review + Approval | Unblock D01 DD | Reviewer assignment |
| **P0** | ISS-003,004,005: Resolve 3 D01 Open Q&A | Complete D01 BD → DD | Human answers |
| **P1** | DEC-301,302,303: Frontend lib decisions (MUI, HTTP, State) | D01 Frontend DD | Human decisions |
| **P1** | D02 Requirement Analysis + Q&A + RD | D02 development start | analyze-requirement skill |
| **P1** | D03 Requirement Analysis + Q&A + RD | D03 development start | analyze-requirement skill |
| **P1** | D04 Requirement Analysis + Q&A + RD | D04 development start | analyze-requirement skill |
| **P1** | D05 Requirement Analysis + Q&A + RD | D05 development start | analyze-requirement skill |
| **P2** | CI/CD Pipeline Design + Implementation | Automated gates | GitHub Actions workflow |
| **P2** | AWS Deployment Design + Approval | Production readiness | create-deployment-design skill |

---

## 9. Traceability Coverage (Current)

| Trace Link | Coverage |
|---|---|
| Requirement → Q&A | ✅ D01: 27 REQ ↔ 20 Q&A fully mapped |
| Q&A → RD | ✅ D01: All 20 Q&A traced to 12 RD IDs |
| RD → AC/NFR | ✅ D01: 23 AC + 7 NFR traced to 12 RD IDs |
| RD → BD | ✅ D01: All 12 RD IDs mapped to BD functions/data/API |
| BD → DD/Code/Test | ❌ Not Started (DD not created) |
| Cross-domain (D01→D02/D03) | ✅ DEC-118,119 traced; QA-D01-21/22/23 open |

---

## 10. Repository Health

| Metric | Value |
|---|---|
| **Git Branch** | main (only branch) |
| **Uncommitted Changes** | README.md modified, new files in ai/context/, ai/rules/, ai/reviews/, docs/ |
| **Last Commit** | `5d43647 Initial commit` (2026-12-06) |
| **Total Files** | ~9,200 (mostly node_modules, target, .git) |
| **Source Files (excl. deps)** | ~200 |
| **Build Status (Native)** | ✅ Backend `mvnw verify` PASS, Frontend `npm run build && npm test && npm run lint` PASS |
| **Test Status (Native)** | ✅ 18 skeleton tests PASS |

---

## 11. Related Documents

- [Project Overview](project-overview.md) — Mục tiêu, phạm vi
- [Business Context](business-context.md) — Domain, business rule
- [Architecture](architecture.md) — Cấu trúc kỹ thuật
- [Technology Stack](tech-stack.md) — Công nghệ áp dụng, version
- [Decision Log](decision-log.md) — Lịch sử quyết định
- [D01 Auth Context](domains/d01-auth-context.md) — Chi tiết trạng thái D01
- [Skeleton Verification Report](../tests/integration/skeleton-verification.md)
- [AI Code Review (Skeleton)](../ai/reviews/skeleton-v1-code-review.md)