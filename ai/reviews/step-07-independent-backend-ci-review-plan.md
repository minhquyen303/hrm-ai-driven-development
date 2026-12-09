# STEP 07 — INDEPENDENT BACKEND CI REVIEW PLAN

### Section 1 — Executive Summary

This Review Plan defines the scope, methodology, and acceptance criteria for the **Independent Review of Backend CI Foundation** (Step 07). The review covers the Backend CI Implementation Report, the staged workflow changes, backend configuration, and integration with the existing Frontend CI (Step 06 approved).

**Review Role**: Independent Reviewer (Backend Engineering, Java/Spring Boot, PostgreSQL, GitHub Actions, QA, Security)

**Reviewed Artifacts**:
- Backend CI Implementation Report (`ai/reviews/backend-ci-implementation-report.md`)
- Staged workflow: `.github/workflows/ci.yml` (diff from Step 06 approved version)
- Backend source: `backend/pom.xml`, `backend/src/main/resources/application.yml`, `backend/mvnw`
- Test evidence: Step 02 Local Validation (HealthControllerTest, PostgresHealthIT)
- Step 06 Approved Frontend CI (baseline for regression check)

**Review Trigger**: Human approval of this Review Plan (`APPROVE STEP 07 REVIEW PLAN`)

---

### Section 2 — Review Items and Methodology

| ID | Review Item | Verification Method | Commands / Evidence Sources | Acceptance Criteria |
|---|---|---|---|---|
| **RV-01** | Project Standards Compliance | Check workflow follows AGENTS.md conventions, Conventional Commits job naming, minimal permissions, no hardcoded secrets, pinned action SHAs, `persist-credentials: false` | Workflow YAML; `grep` for action SHAs; security-rules.md GLOBAL-SEC-01, 12; git-rules.md GLOBAL-GIT-07 | ✅ Full compliance with project standards |
| **RV-02** | Execution Plan Compliance | Verify all 5 mandatory checks (BE-CI-01 through BE-CI-05) present in correct order; deferred items documented | Implementation Report Section 3; workflow steps order | ✅ Implementation matches Execution Plan exactly |
| **RV-03** | Workflow YAML Syntax | Validate YAML structure, required fields, no anchors/aliases, proper indentation | `yamllint` (if available) or visual inspection; Python `yaml.safe_load` | ✅ Clean, valid YAML |
| **RV-04** | Java and Runner Compatibility | Java 21 (Temurin) is LTS; `pom.xml` java.version=21; `setup-java` v6.3.0 supports Java 21; `ubuntu-latest` includes Temurin 21 | pom.xml; action release notes; GitHub runner images doc | ✅ Java 21 LTS compatible with project and runner |
| **RV-05** | Maven/Gradle Configuration | Maven Wrapper 3.9.12 verified; `pom.xml` parent spring-boot-starter-parent 3.5.16; profiles correct; failsafe/surefire configured | `.mvn/wrapper/maven-wrapper.properties`; `pom.xml` profiles; `mvn help:effective-pom` (conceptual) | ✅ Correct Maven config for Spring Boot 3.5.16 |
| **RV-06** | Build Tool Wrapper | `mvnw` is POSIX shell script, executable, LF line endings; `mvnw.cmd` exists; SHA-256 in wrapper properties verified | `file backend/mvnw`; `sha256sum backend/.mvn/wrapper/maven-wrapper.jar` | ✅ Wrapper executable and verified |
| **RV-07** | Dependency Configuration and Cache | `cache: maven` with `cache-dependency-path: backend/pom.xml`; no hardcoded settings.xml; local repo in `${user.home}/.m2/repository` | Workflow setup-java step; Maven settings step | ✅ Cache correctly configured; no custom settings conflicts |
| **RV-08** | Working Directory | Job-level `defaults.run.working-directory: backend`; all `run` commands execute from `backend/` without manual `cd` | Workflow lines 49-51; step run commands | ✅ Working directory correctly set at job level |
| **RV-09** | Compile and Build | Single lifecycle `clean verify -Pintegration` runs: compile → unit test (surefire) → package → integration test (failsafe) → verify; no redundant lifecycle phases | Workflow step 82; `pom.xml` profiles; Maven default lifecycle | ✅ Correct single lifecycle; no duplicate execution |
| **RV-10** | Unit Test | Surefire runs `*Test.java` (not `*IT.java`); Step 02: 3/3 unit tests PASS; test command would be `./mvnw test` | `pom.xml` default; Step 02 evidence; surefire configuration | ✅ Unit tests configured and baseline PASS |
| **RV-11** | Integration Test | Failsafe runs `*IT.java` via `integration` profile; Step 02: 3/3 integration tests PASS; requires PostgreSQL | `pom.xml` integration profile; `PostgresHealthIT`; Step 02 evidence | ✅ Integration tests configured and baseline PASS |
| **RV-12** | PostgreSQL Configuration | Service container: `postgres:17.12-bookworm`; healthcheck `pg_isready`; port 5432; env vars for DB name/user/password | Workflow lines 52-65; docker-compose.yml consistency | ✅ PostgreSQL 17.12 matches local; healthcheck valid |
| **RV-13** | Database Isolation | Test DB `hrm_local` separate from production; service container ephemeral; no production data; synthetic only | `POSTGRES_DB: hrm_local`; service container lifecycle; security-rules GLOBAL-SEC-03 | ✅ Isolated test database; no real data |
| **RV-14** | Flyway Migration | Flyway enabled, `validate-on-migrate: true`, `clean-disabled: true`; migration V1 validated in integration test | `application.yml` spring.flyway; `PostgresHealthIT.flyway.validate()` | ✅ Flyway validation runs in CI via integration test |
| **RV-15** | Test Profile and Environment | `integration` Maven profile activates failsafe; env vars `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD` injected; `application.yml` uses placeholders | Workflow step 82-88; `application.yml` datasource; `pom.xml` profile | ✅ Test profile isolates integration tests; env vars correct |
| **RV-16** | Error Propagation | Zero `continue-on-error: true`; zero `|| true` or exit code masking; all steps fail-fast | `grep -n "continue-on-error" .github/workflows/ci.yml`; visual inspection | ✅ No error masking; fail-fast behavior correct |
| **RV-17** | Security and Permissions | Workflow-level `permissions: contents: read`; checkout `persist-credentials: false`; actions pinned to full SHAs; PostgreSQL password via `${{ secrets.CI_DB_PASSWORD }}`; no AWS creds; no deployment jobs | Workflow lines 9-10, 22-24, 68-71, 73-79, 83-88; security-rules.md GLOBAL-SEC-01, 12 | ✅ Strong security posture; secrets via GitHub Actions; minimal perms |
| **RV-18** | Frontend CI Regression | Diff Step 06 workflow vs current: frontend job ID, name, steps, commands, triggers, permissions unchanged | `git diff 9a4a281 HEAD -- .github/workflows/ci.yml` (frontend section only) | ✅ Zero regression in Frontend CI |
| **RV-19** | CI Foundation Scope | Two jobs only: `frontend` + `backend`; no Docker build, no AWS/CD, no security scans, no E2E; scope documented as "CI Foundation" | Workflow jobs list; Implementation Report Section 11 | ✅ Scope correctly limited; extensible |
| **RV-20** | Staged Candidate Integrity | Branch: `chore/setup-ci`; HEAD: `9a4a281fa26f50daa24e6333d8f5c49f1770b235`; Staged tree ID: `6ac9481b81ff688079683a1f812f357fb4c9d081`; exactly 1 staged file; working tree clean | `git status`; `git write-tree`; `git diff --staged --name-only` | ✅ Candidate integrity verified; no unauthorized changes |
| **RV-21** | Commit and Push Readiness | All RV-01 through RV-20 = PASS; zero BLOCKER findings; proposed commit message valid Conventional Commits (`ci` type) | Review results aggregate; commit message format | ✅ Ready for commit and push (after secret configured) |

---

### Section 3 — Side Effects and Constraints

| Constraint | Handling |
|---|---|
| **No source code changes** | Only `.github/workflows/ci.yml` is staged; verify no other files modified |
| **No Git index changes** | Read-only inspection; `git diff --staged` only |
| **No command execution outside plan** | Only verification commands listed above (grep, cat, git, file) |
| **No secret exposure** | Never log/print secret values; verify secret reference syntax only |
| **No database modification** | No DB commands; review config only |
| **Pre-push blocker** | `CI_DB_PASSWORD` secret must be configured in GitHub repo settings before push (Implementation Report Section 12) |

---

### Section 4 — Deferred Items (Carried Forward, Not Blockers)

| Finding ID | Severity | Issue | Target Step |
|---|---|---|---|
| **FIND-004** | HIGH | Backend CI: hardcoded test DB password in baseline | **PARTIALLY RESOLVED** — Now uses `${{ secrets.CI_DB_PASSWORD }}`; secret config required |
| **FIND-005** | MEDIUM | Backend CI: E2E tests not configured | Future Step |
| **FIND-006** | MEDIUM | Backend CI: Docker build not validated | Step 08 (Docker CI) |
| **FIND-007** | MEDIUM | Backend CI: Security scans (dependency-check) not configured | Future Step |
| **FIND-008** | LOW | Frontend CI: Coverage gates not configured | Future Step |
| **FIND-009** | LOW | Frontend CI: Security audit (npm audit) not in CI | Future Step |
| **FIND-010** | LOW | Backend CI: `mvnw dependency-check:check` not in CI | Future Step |
| **NEW-001** | MEDIUM | GitHub Actions secret `CI_DB_PASSWORD` not yet configured | **Pre-push requirement** (Implementation Report Section 12) |
| **NEW-002** | LOW | PostgreSQL image `17.12-bookworm` vs `17.12-trixie` | Observing (both exist per Human) |

> All deferred items are **explicitly documented** and **NOT blockers** for Step 07 review completion per Review Plan constraints.

---

### Section 5 — Evidence Checklist (Pre-Review)

- [ ] Backend CI Implementation Report read
- [ ] Current workflow `.github/workflows/ci.yml` read
- [ ] Step 06 approved workflow (commit `9a4a281`) read for regression baseline
- [ ] `backend/pom.xml` read
- [ ] `backend/src/main/resources/application.yml` read
- [ ] `backend/mvnw` verified (executable, LF)
- [ ] Step 02 Local Validation evidence reviewed (3/3 unit tests, 3/3 integration tests, Flyway)
- [ ] Global rules: project-rules, security-rules, git-rules, ai-governance-rules, architecture-rules, database-rules
- [ ] Phase rules: coding-rules, testing-rules
- [ ] Tech stack context read
- [ ] Staged tree ID verified: `6ac9481b81ff688079683a1f812f357fb4c9d081`

---

### Section 6 — Deliverable

Upon Human Approval of this Review Plan (`APPROVE STEP 07 REVIEW PLAN`):

1. Execute Phase B — Independent Review per methodology above
2. Produce **INDEPENDENT BACKEND CI REVIEW REPORT — HRM** with:
   - Section 1: Executive Summary
   - Section 2: Review Results (table with 21 items)
   - Section 3: Review Findings (BLOCKER/HIGH/MEDIUM/LOW)
   - Section 4: Database and Test Assessment
   - Section 5: Reviewed Candidate Identity
   - Section 6: Final Review Verdict (PASS/FAIL/BLOCKED)
3. Stop and await Human Approval of Review Report

---

### Section 7 — Approval Request

**Dừng lại chờ:**

**APPROVE STEP 07 REVIEW PLAN**

---
*Review Plan prepared by Independent Reviewer per AGENTS.md and Step 07 instructions.*