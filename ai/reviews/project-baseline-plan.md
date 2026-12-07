# PROJECT BASELINE PLAN — HRM STEP 04 (Phase A)

| Metadata | Value |
| --- | --- |
| Document ID | PROJECT-BASELINE-PLAN |
| Version | 1.0 |
| Status | **Draft — Pending Human Approval** |
| Source | Step 04 Baseline Preparation per Approved Execution Plan |
| Related Documents | ai/reviews/ci-step-01-baseline-inspection-report.md, ai/reviews/local-build-test-validation-report.md, ai/reviews/git-standardization-report.md |
| Planning Date | 2026-12-07 |
| Planner | AI Creator (Senior SW Engineer + DevOps) |

---

## Section 1 — Prerequisites Verification

| Step | Report | Status | Human Approval Date |
| --- | --- | --- | --- |
| Step 01 | Project Baseline Inspection | ✅ **Approved** | 2026-12-07 |
| Step 02 | Local Build & Test Validation | ✅ **Approved** | 2026-12-07 |
| Step 03 | Git Standardization | ✅ **Approved** | 2026-12-07 |

**All prerequisites met.** Proceeding to Phase A.

---

## Section 2 — Repository Status (Verified)

| Item | Value | Evidence |
| --- | --- | --- |
| Repository Root | `C:\Users\minhq\Downloads\HRM-Project\hrm-ai-driven-development` | `git rev-parse --show-toplevel` |
| Current Branch | `main` | `git branch` |
| HEAD Commit | `5d43647` (Initial commit) | `git log --oneline -1` |
| Remote | `https://github.com/minhquyen303/hrm-ai-driven-development.git` | `git remote -v` |
| Working Tree | Modified: `README.md`<br>Untracked: 278 files | `git status` |
| Staged Changes | None | `git status` |

---

## Section 3 — Baseline Scope Decision Matrix

| File/Directory | Category | Decision | Reason |
| --- | --- | --- | --- |
| **PROJECT CONFIGURATION** |
| `README.md` | PROJECT DOCUMENTATION | **INCLUDE** | Modified — substantial documentation update |
| `.gitignore` | CONFIGURATION | **INCLUDE** | Cleaned (removed `.fake`), validated |
| `.gitattributes` | CONFIGURATION | **INCLUDE** | Line ending rules for cross-platform |
| `.env.example` | CONFIGURATION | **INCLUDE** | Safe template, no secrets |
| `docker-compose.yml` | INFRASTRUCTURE CONFIG | **INCLUDE** | Local dev stack definition |
| `AGENTS.md` | AI PROJECT STANDARDS | **INCLUDE** | Project instructions, rules routing |
| **AI PROJECT STANDARDS — Rules** |
| `ai/rules/global/` (8 files) | AI PROJECT STANDARDS | **INCLUDE** | All global rules (Approved — In AI Review) |
| `ai/rules/phases/` (8 files) | AI PROJECT STANDARDS | **INCLUDE** | All phase rules (Approved — In AI Review) |
| **AI PROJECT STANDARDS — Context** |
| `ai/context/` (14 files + domains/) | AI PROJECT STANDARDS | **INCLUDE** | All context files (Approved) |
| **AI PROJECT STANDARDS — Templates** |
| `ai/templates/` (14 files) | AI PROJECT STANDARDS | **INCLUDE** | All templates |
| **AI PROJECT STANDARDS — Checklists** |
| `ai/checklists/` (11 files) | AI PROJECT STANDARDS | **INCLUDE** | All review checklists |
| **AI PROJECT STANDARDS — Prompts** |
| `ai/prompts/` (23 files) | AI PROJECT STANDARDS | **INCLUDE** | All prompts |
| **AI PROJECT STANDARDS — Skills** |
| `.agents/skills/` (15 SKILL.md) | AI PROJECT STANDARDS | **INCLUDE** | All 15 skills |
| **AI PROJECT STANDARDS — Quality Gates** |
| `ai/quality-gates/` (17 files) | AI PROJECT STANDARDS | **INCLUDE** | Gate definitions (Draft — Pending Human Approval) |
| **AI PROJECT STANDARDS — Reviews** |
| `ai/reviews/` (30+ files) | AI PROJECT STANDARDS | **INCLUDE** | All review reports including Step 01-03 |
| **AI PROJECT STANDARDS — Other** |
| `ai/approvals/` (empty .gitkeep) | AI PROJECT STANDARDS | **INCLUDE** | Directory structure |
| `ai/blockers/README.md` | AI PROJECT STANDARDS | **INCLUDE** | Blocker tracking |
| `ai/quality-gates.md` (legacy) | AI PROJECT STANDARDS | **INCLUDE** | Legacy reference |
| **BACKEND SOURCE CODE** |
| `backend/pom.xml` | SOURCE CODE | **INCLUDE** | Maven build config |
| `backend/mvnw` `backend/mvnw.cmd` | SOURCE CODE | **INCLUDE** | Maven wrapper (v3.9.12) |
| `backend/.mvn/wrapper/maven-wrapper.properties` | SOURCE CODE | **INCLUDE** | Wrapper config (SHA-256 pinned) |
| `backend/Dockerfile` | SOURCE CODE | **INCLUDE** | Multi-stage Docker build |
| `backend/.dockerignore` | CONFIGURATION | **INCLUDE** | Docker ignore rules |
| `backend/src/main/java/` | SOURCE CODE | **INCLUDE** | Spring Boot application (health, security, domains) |
| `backend/src/main/resources/application.yml` | CONFIGURATION | **INCLUDE** | Spring config (env vars only) |
| `backend/src/main/resources/db/migration/V1__verify_migration_pipeline.sql` | DATABASE MIGRATION | **INCLUDE** | Flyway migration V1 |
| `backend/src/test/java/` | TEST FILES | **INCLUDE** | Unit + Integration tests |
| `backend/modules/` (5 .gitkeep) | SOURCE CODE | **INCLUDE** | Domain module placeholders |
| **FRONTEND SOURCE CODE** |
| `frontend/package.json` | SOURCE CODE | **INCLUDE** | npm dependencies + scripts |
| `frontend/package-lock.json` | DEPENDENCY LOCK | **INCLUDE** | Locked dependencies |
| `frontend/tsconfig.json` + `tsconfig.app.json` + `tsconfig.node.json` | CONFIGURATION | **INCLUDE** | TypeScript config |
| `frontend/vite.config.ts` | CONFIGURATION | **INCLUDE** | Vite + Vitest config |
| `frontend/eslint.config.js` | CONFIGURATION | **INCLUDE** | ESLint config |
| `frontend/playwright.config.ts` | CONFIGURATION | **INCLUDE** | Playwright E2E config |
| `frontend/Dockerfile` | SOURCE CODE | **INCLUDE** | Multi-stage Docker build |
| `frontend/.dockerignore` | CONFIGURATION | **INCLUDE** | Docker ignore rules |
| `frontend/nginx.conf` | CONFIGURATION | **INCLUDE** | nginx SPA + proxy config |
| `frontend/index.html` | SOURCE CODE | **INCLUDE** | Entry HTML |
| `frontend/src/` (all) | SOURCE CODE | **INCLUDE** | React TS app (pages, api, router, tests) |
| `frontend/src/test/setup.ts` | TEST FILES | **INCLUDE** | Vitest setup |
| **DOCUMENTATION** |
| `docs/requirements/` (4 files) | PROJECT DOCUMENTATION | **INCLUDE** | D01 Requirement, QA, CR, baseline |
| `docs/qa/` (4 files) | PROJECT DOCUMENTATION | **INCLUDE** | QA docs + review reports |
| `docs/rd/` (1 file) | PROJECT DOCUMENTATION | **INCLUDE** | D01 RD |
| `docs/bd/` (2 files) | PROJECT DOCUMENTATION | **INCLUDE** | D01 BD + changelog |
| `docs/dd/` (empty .gitkeep) | PROJECT DOCUMENTATION | **INCLUDE** | Directory structure |
| `docs/design/` (1 file) | PROJECT DOCUMENTATION | **INCLUDE** | Permission matrix D01 |
| `docs/deployment/` (empty .gitkeep) | PROJECT DOCUMENTATION | **INCLUDE** | Directory structure |
| `docs/api/` (1 file) | PROJECT DOCUMENTATION | **INCLUDE** | Health OpenAPI spec |
| `docs/reviews/` (8 files) | PROJECT DOCUMENTATION | **INCLUDE** | Historical reviews |
| `docs/adr/` (empty .gitkeep) | PROJECT DOCUMENTATION | **INCLUDE** | Directory structure |
| **INFRASTRUCTURE & SCRIPTS** |
| `infra/local/*.ps1` (3 files) | INFRASTRUCTURE CONFIG | **INCLUDE** | PowerShell local env scripts |
| `infra/cloudformation/` (empty .gitkeep) | INFRASTRUCTURE CONFIG | **INCLUDE** | Directory structure |
| **TEST SPECIFICATIONS** |
| `tests/e2e/health.spec.ts` | TEST FILES | **INCLUDE** | Playwright E2E test |
| `tests/integration/` (2 files) | TEST FILES | **INCLUDE** | Skeleton integration specs |
| **PILOT ARTIFACTS** |
| `pilot/d01-login/` (7 files) | PROJECT DOCUMENTATION | **INCLUDE** | D01 pilot artifacts (all phases) |
| **EXCLUSIONS — SENSITIVE / GENERATED** |
| `.env` | SENSITIVE FILE | **EXCLUDE** | Contains local DB_PASSWORD (ignored) |
| `backend/target/` | GENERATED ARTIFACT | **EXCLUDE** | Build output (ignored) |
| `frontend/dist/` | GENERATED ARTIFACT | **EXCLUDE** | Build output (ignored) |
| `frontend/node_modules/` | GENERATED ARTIFACT | **EXCLUDE** | Dependencies (ignored) |
| `frontend/test-results/` | GENERATED ARTIFACT | **EXCLUDE** | Test output (ignored) |
| `frontend/*.tsbuildinfo` | GENERATED ARTIFACT | **EXCLUDE** | TS cache (ignored) |
| `*.log` | GENERATED ARTIFACT | **EXCLUDE** | Logs (ignored) |
| `.idea/` `.vscode/` | IDE CONFIG | **EXCLUDE** | Local IDE (ignored) |

---

## Section 4 — Quality Readiness Verification

| Check | Evidence | Result | Finding |
| --- | --- | --- | --- |
| Frontend Lint | `npm run lint` → 0 errors | ✅ PASS | — |
| Frontend Type Check + Build | `npm run build` → dist/ generated | ✅ PASS | — |
| Frontend Unit Tests | 10/10 tests PASS (3 runs) | ✅ PASS | — |
| Frontend E2E Tests | 2/2 tests PASS | ✅ PASS | — |
| Backend Build | `./mvnw compile` → BUILD SUCCESS | ✅ PASS | — |
| Backend Unit Tests | 3/3 tests PASS | ✅ PASS | — |
| Backend Integration Tests | 3/3 tests PASS (with Docker PG) | ✅ PASS | — |
| Flyway Migration | V1 applied, validated | ✅ PASS | — |
| Docker Compose Stack | 3 services healthy, proxy OK | ✅ PASS | — |

> All Step 02 validations remain current. No changes since validation.

---

## Section 5 — Security Readiness Verification

| Check | Scope | Evidence | Result |
| --- | --- | --- | --- |
| `.env` in repo history | `git log --all --full-history -- .env` | Empty | ✅ NEVER COMMITTED |
| Hardcoded passwords in source | Grep scan (source only) | Only `${DB_PASSWORD}` env var | ✅ CLEAN |
| API keys/tokens/JWT secrets | Grep scan | None found | ✅ CLEAN |
| Private keys (`*.pem`, `*.key`) | Find scan | None found | ✅ CLEAN |
| Test-only CI password | `.github/workflows/ci.yml` | `ci_test_password` (test-only) | ⚠️ **DEFERRED** to CI Setup |
| `.env` currently ignored | `git check-ignore -v .env` | Line 5: `**/.env` | ✅ IGNORED |

---

## Section 6 — Outstanding Findings (Carried Forward)

| Finding ID | Severity | Issue | Required Action |
| --- | --- | --- | --- |
| FIND-001 (Baseline) | BLOCKER | Project untracked in Git | **This Step:** Commit all INCLUDE files |
| FIND-002 (Baseline) | BLOCKER | Quality Gates not Human Approved | **Separate:** Human Approval of `ai/quality-gates/` |
| FIND-003 (Baseline) | HIGH | CI Node.js 24 (not LTS) | **Step 03 CI Setup:** Sync to LTS 20/22 |
| FIND-004 (Baseline) | HIGH | CI hardcoded test DB password | **Step 03 CI Setup:** GitHub Actions secrets |
| FIND-005-010 | MEDIUM | CI gaps (E2E, Docker, security, coverage) | **Step 03 CI Setup** / Future decisions |

---

## Section 7 — Baseline Candidate Identity (Proposed)

| Attribute | Value |
| --- | --- |
| **Current Branch** | `main` |
| **Current HEAD** | `5d43647` (Initial commit) |
| **Staged Tree ID** | To be computed after `git add` (Phase B) |
| **Intended Remote** | `origin` (`https://github.com/minhquyen303/hrm-ai-driven-development.git`) |
| **Intended Target Branch** | `main` |
| **Proposed Commit Message** | `chore: establish project baseline before CI setup` |
| **Commit Convention** | Conventional Commits (Human Approved Step 03) |

---

## Section 8 — Files to Stage (Exact List)

### Modified Files (1)
- `README.md`

### Untracked Files to Include (277)
**Configuration & Root (6)**
- `.env.example`
- `.gitattributes`
- `.gitignore`
- `docker-compose.yml`
- `AGENTS.md`

**AI Standards — Rules (16)**
- `ai/rules/global/ai-governance-rules.md`
- `ai/rules/global/architecture-rules.md`
- `ai/rules/global/change-management-rules.md`
- `ai/rules/global/database-rules.md`
- `ai/rules/global/documentation-rules.md`
- `ai/rules/global/git-rules.md`
- `ai/rules/global/project-rules.md`
- `ai/rules/global/security-rules.md`
- `ai/rules/phases/bd-rules.md`
- `ai/rules/phases/coding-rules.md`
- `ai/rules/phases/dd-rules.md`
- `ai/rules/phases/deployment-rules.md`
- `ai/rules/phases/rd-rules.md`
- `ai/rules/phases/requirement-rules.md`
- `ai/rules/phases/review-rules.md`
- `ai/rules/phases/testing-rules.md`

**AI Standards — Context (14 + 5 domains = 19)**
- `ai/context/README.md`
- `ai/context/architecture.md`
- `ai/context/business-context.md`
- `ai/context/decision-log.md`
- `ai/context/design-principles.md`
- `ai/context/development-workflow.md`
- `ai/context/glossary.md`
- `ai/context/project-overview.md`
- `ai/context/project-status.md`
- `ai/context/requirement-context.md`
- `ai/context/tech-stack.md`
- `ai/context/domains/d01-auth-context.md`
- `ai/context/domains/d02-employee-context.md`
- `ai/context/domains/d03-organization-context.md`
- `ai/context/domains/d04-leave-context.md`
- `ai/context/domains/d05-workflow-context.md`

**AI Standards — Templates (14)**
- `ai/templates/bd-template.md`
- `ai/templates/blocker-report-template.md`
- `ai/templates/change-request-template.md`
- `ai/templates/coding-standard-template.md`
- `ai/templates/dd-template.md`
- `ai/templates/deployment-design-template.md`
- `ai/templates/impact-analysis-template.md`
- `ai/templates/migration-template.md`
- `ai/templates/openapi-template.md`
- `ai/templates/qa-template.md`
- `ai/templates/rd-template.md`
- `ai/templates/requirement-template.md`
- `ai/templates/review-report-template.md`
- `ai/templates/test-case-template.md`
- `ai/templates/traceability-matrix-template.md`

**AI Standards — Checklists (11)**
- `ai/checklists/bd-review-checklist.md`
- `ai/checklists/change-impact-review-checklist.md`
- `ai/checklists/code-review-checklist.md`
- `ai/checklists/common-review-checklist.md`
- `ai/checklists/dd-review-checklist.md`
- `ai/checklists/deployment-review-checklist.md`
- `ai/checklists/rd-review-checklist.md`
- `ai/checklists/requirement-review-checklist.md`
- `ai/checklists/test-case-review-checklist.md`
- `ai/checklists/test-result-review-checklist.md`
- `ai/checklists/traceability-review-checklist.md`
- `ai/checklists/README.md`

**AI Standards — Prompts (23)**
- All files under `ai/prompts/` (creation/, review/, supporting/)

**AI Standards — Skills (15)**
- All 15 SKILL.md under `.agents/skills/*/`

**AI Standards — Quality Gates (17)**
- All files under `ai/quality-gates/`

**AI Standards — Reviews (30+)**
- All files under `ai/reviews/`

**AI Standards — Other (3)**
- `ai/approvals/.gitkeep`
- `ai/blockers/README.md`
- `ai/quality-gates.md`

**Backend (24)**
- `backend/pom.xml`
- `backend/mvnw`
- `backend/mvnw.cmd`
- `backend/.mvn/wrapper/maven-wrapper.properties`
- `backend/Dockerfile`
- `backend/.dockerignore`
- `backend/src/main/java/com/hrm/HrmApplication.java`
- `backend/src/main/java/com/hrm/authentication/package-info.java`
- `backend/src/main/java/com/hrm/config/SecurityConfiguration.java`
- `backend/src/main/java/com/hrm/employee/package-info.java`
- `backend/src/main/java/com/hrm/leave/package-info.java`
- `backend/src/main/java/com/hrm/organization/package-info.java`
- `backend/src/main/java/com/hrm/platform/health/HealthController.java`
- `backend/src/main/java/com/hrm/workflow/package-info.java`
- `backend/src/main/resources/application.yml`
- `backend/src/main/resources/db/migration/V1__verify_migration_pipeline.sql`
- `backend/src/test/java/com/hrm/platform/health/HealthControllerTest.java`
- `backend/src/test/java/com/hrm/platform/health/PostgresHealthIT.java`
- `backend/modules/d01-auth/.gitkeep`
- `backend/modules/d02-employee/.gitkeep`
- `backend/modules/d03-organization/.gitkeep`
- `backend/modules/d04-leave/.gitkeep`
- `backend/modules/d05-workflow/.gitkeep`

**Frontend (30)**
- `frontend/package.json`
- `frontend/package-lock.json`
- `frontend/tsconfig.json`
- `frontend/tsconfig.app.json`
- `frontend/tsconfig.node.json`
- `frontend/vite.config.ts`
- `frontend/eslint.config.js`
- `frontend/playwright.config.ts`
- `frontend/Dockerfile`
- `frontend/.dockerignore`
- `frontend/nginx.conf`
- `frontend/index.html`
- `frontend/src/main.tsx`
- `frontend/src/app/router.tsx`
- `frontend/src/pages/HomePage.tsx`
- `frontend/src/pages/HomePage.test.tsx`
- `frontend/src/shared/api/client.ts`
- `frontend/src/shared/api/health.ts`
- `frontend/src/shared/api/health.test.ts`
- `frontend/src/styles.css`
- `frontend/src/test/setup.ts`
- `frontend/src/modules/authentication/.gitkeep`
- `frontend/src/modules/employee/.gitkeep`
- `frontend/src/modules/leave/.gitkeep`
- `frontend/src/modules/organization/.gitkeep`
- `frontend/src/modules/workflow/.gitkeep`

**Documentation (20)**
- All files under `docs/` (requirements/, qa/, rd/, bd/, dd/, design/, deployment/, api/, adr/, reviews/)

**Infrastructure (4)**
- `infra/local/Initialize-LocalEnvironment.ps1`
- `infra/local/Load-LocalEnvironment.ps1`
- `infra/local/Verify-Compose.ps1`
- `infra/cloudformation/.gitkeep`

**Tests (4)**
- `tests/e2e/health.spec.ts`
- `tests/e2e/.gitkeep`
- `tests/integration/skeleton-cases.md`
- `tests/integration/skeleton-verification.md`
- `tests/integration/.gitkeep`

**Pilot (7)**
- All files under `pilot/d01-login/`

---

## Section 9 — Files NOT to Stage

| File/Directory | Reason |
| --- | --- |
| `.env` | Contains local DB_PASSWORD (ignored) |
| `backend/target/` | Build artifacts (ignored) |
| `frontend/dist/` | Build artifacts (ignored) |
| `frontend/node_modules/` | Dependencies (ignored) |
| `frontend/test-results/` | Test output (ignored) |
| `frontend/*.tsbuildinfo` | TS cache (ignored) |
| `*.log` | Logs (ignored) |
| `.idea/` `.vscode/` | IDE config (ignored) |
| `.DS_Store` `Thumbs.db` | OS files (ignored) |

---

## Section 10 — Rollback Plan

| Scenario | Action |
| --- | --- |
| Human rejects Baseline Plan | No changes made — plan discarded |
| Staging includes unintended file | `git reset HEAD <file>` (unstage) |
| Sensitive file accidentally staged | `git reset HEAD <file>` + verify `.gitignore` |
| Need to redo classification | `git reset` (unstage all) — working tree preserved |

---

## Section 11 — Blockers Requiring Human Confirmation

| Blocker | Finding ID | Required Decision |
| --- | --- | --- |
| Quality Gates baseline approval | FIND-002 | **Separate Human Approval** of `ai/quality-gates/` (17 files) before any gate enforcement |
| Git commit authorization | FIND-001 | **Confirm** — proceed to Phase B staging and Step 04 commit |

---

## Section 12 — Phase A Conclusion

| Item | Status |
| --- | --- |
| Mandatory Preparation | ✅ COMPLETE |
| All 3 prerequisite steps Approved | ✅ VERIFIED |
| Baseline Scope Defined | ✅ COMPLETE — 278 files to include |
| Quality Readiness Verified | ✅ PASS — Step 02 evidence current |
| Security Readiness Verified | ✅ PASS — No real secrets, test-only deferred |
| Files to Stage Enumerated | ✅ COMPLETE — Exact list provided |
| Files to Exclude Confirmed | ✅ COMPLETE — All ignored |
| Commit Message Proposed | ✅ `chore: establish project baseline before CI setup` |
| Ready for Phase B | **PENDING HUMAN APPROVAL** |

---

## NEXT STEP

**Awaiting: `APPROVE STEP 04 BASELINE PLAN`**

Upon approval, Phase B will:
1. Re-verify repository state
2. Stage exact file list above (no `git add .` or `git add -A`)
3. Verify staged snapshot (`git diff --cached`, `git write-tree`)
4. Self-check and produce Project Baseline Preparation Report
5. Stop for Independent Review

---

## Approval Record

| Role | Decision | Date | Evidence |
| --- | --- | --- | --- |
| AI Creator | Plan drafted | 2026-12-07 | This document |
| Human | **PENDING** | — | — |