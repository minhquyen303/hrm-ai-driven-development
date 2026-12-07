# Code Approval Gate (QG-06)

| Metadata | Value |
| --- | --- |
| Document ID | HRM-QG-06-CODE |
| Version | 1.0 |
| Status | Draft — Pending Human Approval |
| Gate ID | QG-06 |
| Phase | Phase 6: Code Implementation → Phase 7: Test Case Creation |
| Related Documents | [Common Gate Policy](common-gate-policy.md), [Coding Rules](ai/rules/phases/coding-rules.md), [Testing Rules](ai/rules/phases/testing-rules.md), [Security Rules](ai/rules/global/security-rules.md), [Database Rules](ai/rules/global/database-rules.md), [Code Review Checklist](ai/checklists/code-review-checklist.md), [Architecture Rules](ai/rules/global/architecture-rules.md) |

---

## 1. Objective

Confirm that implemented code (backend, frontend, migrations, tests) matches the approved DD/OpenAPI, complies with architecture/coding/domain boundaries, passes all automated checks (build, lint, typecheck, unit/integration tests), and is secure — ready for Test Case creation and execution.

---

## 2. Scope

Applies to each code delivery (per domain, component, or sprint). Must PASS before Test Case Gate (QG-07) and Test Execution (QG-08).

---

## 3. Entry Conditions

| ID | Condition | Verification |
|---|---|---|
| EC-06-01 | QG-05 DD Gate = PASS | Check QG-05 record |
| EC-06-02 | Code changes in version control (feature branch) | Git branch exists with commits |
| EC-06-03 | DD/OpenAPI approved versions available | QG-05 PASS record |
| EC-06-04 | CI pipeline configured and passing | CI status green |

---

## 4. Required Inputs

| ID | Artifact | Status Required | Location |
|---|---|---|---|
| IN-06-01 | Source Code (Backend) | Committed | `backend/src/` |
| IN-06-02 | Source Code (Frontend) | Committed | `frontend/src/` |
| IN-06-03 | Database Migrations (Flyway) | Committed | `backend/db/migration/` |
| IN-06-04 | Unit Tests | Committed | `backend/src/test/`, `frontend/src/test/` |
| IN-06-05 | Integration Tests | Committed | `backend/src/integrationTest/`, `frontend/cypress/` |
| IN-06-06 | Approved DD/OpenAPI | Approved (QG-05 PASS) | `docs/design/dd/`, `docs/api/` |
| IN-06-07 | Code Review Checklist | Approved for AI Review | `ai/checklists/code-review-checklist.md` |
| IN-06-08 | Coding Rules | Approved — In AI Review | `ai/rules/phases/coding-rules.md` |
| IN-06-09 | Testing Rules | Approved — In AI Review | `ai/rules/phases/testing-rules.md` |
| IN-06-10 | Security Rules | Approved — In AI Review | `ai/rules/global/security-rules.md` |
| IN-06-11 | Database Rules | Approved — In AI Review | `ai/rules/global/database-rules.md` |
| IN-06-12 | Architecture Rules | Approved — In AI Review | `ai/rules/global/architecture-rules.md` |

---

## 5. Mandatory Criteria

| ID | Criterion | Checklist Ref | Evidence | Severity |
|---|---|---|---|---|
| MC-06-01 | **DD Compliance**: Code matches DD component design, interfaces, logic, data model | CODE-01 | Traceability: DD Component → Code files | Critical |
| MC-06-02 | **API Contract Compliance**: Backend implements OpenAPI spec exactly; FE consumes per spec | CODE-02 | OpenAPI validation + contract tests | Critical |
| MC-06-03 | **Database Schema Compliance**: Migrations produce schema matching DD; Flyway valid | CODE-03 | Flyway migrate + schema diff | Critical |
| MC-06-04 | **Architecture Compliance**: Modular monolith boundaries; no cross-domain violations | CODE-04 | ArchUnit / dependency analysis | Critical |
| MC-06-05 | **Domain Boundary Respect**: D01-D05 isolation; shared kernel only via defined interfaces | CODE-05 | Package/namespace analysis | Critical |
| MC-06-06 | **Coding Standards**: Naming, formatting, patterns per coding-rules.md; lint PASS | CODE-06 | ESLint/Prettier/Checkstyle PASS | Critical |
| MC-06-07 | **Type Safety**: TypeScript strict mode PASS; Java compilation PASS; no `any`/`raw types` | CODE-07 | `tsc --noEmit`, `mvn compile` | Critical |
| MC-06-08 | **Build Success**: Full build (backend + frontend) passes in CI | CODE-08 | CI build logs | Critical |
| MC-06-09 | **Security - No Secrets**: No hardcoded passwords, tokens, API keys, real data | CODE-09 | Secret scan (truffleHog/git-secrets) | Critical |
| MC-06-10 | **Security - AuthN/AuthZ**: JWT HS256 30min, BCrypt cost=12, RBAC+Data Scope, token_version | CODE-10 | Security test + code review | Critical |
| MC-06-11 | **Security - Input Validation**: All endpoints validate per DD; no injection vulnerabilities | CODE-11 | SAST scan + validation tests | Critical |
| MC-06-12 | **Unit Tests Pass**: All unit tests PASS (actual execution, not inferred) | CODE-12 | Test reports (JUnit, Vitest) | Critical |
| MC-06-13 | **Integration Tests Pass**: Relevant integration tests PASS (dynamic, not mocked only) | CODE-13 | Test reports + Testcontainers | Critical |
| MC-06-14 | **Test Coverage**: Minimum thresholds met (per testing-rules.md); critical paths covered | CODE-14 | Coverage reports (JaCoCo, c8) | Major |
| MC-06-15 | **Code Review Complete**: AI Review using code-review-checklist.md with findings resolved | CODE-15 | AI Review report | Critical |
| MC-06-16 | **Traceability**: Code ↔ DD ↔ BD ↔ RD ↔ REQ bidirectional; commit messages reference IDs | CODE-16 | Traceability matrix + git log | Major |
| MC-06-17 | **Documentation**: Code comments, README updates, API docs generated from code | CODE-17 | Doc generation + review | Minor |
| MC-06-18 | **Performance**: No obvious N+1, missing indexes, blocking calls; profiles attached if critical | CODE-18 | Profiling / query analysis | Major |
| MC-06-19 | **Migration Safety**: Flyway migrations reversible, idempotent where possible, tested on copy | CODE-19 | Migration test logs | Major |
| MC-06-20 | **Version Control**: Feature branch clean; commits atomic; messages conventional | CODE-20 | Git log review | Minor |

---

## 6. Evidence Requirements

| Evidence | Format | Source |
|---|---|---|
| Source Code | Git repository | `backend/`, `frontend/` |
| Build Logs | CI pipeline output | GitHub Actions / GitLab CI |
| Test Reports | JUnit XML, Vitest JSON, Coverage | `backend/build/reports/`, `frontend/coverage/` |
| Lint/TypeCheck Output | Tool output | ESLint, tsc, Checkstyle, SpotBugs |
| Security Scan Reports | SAST, Secret scan, Dependency scan | `security-reports/` |
| OpenAPI Validation | Contract test results | `backend/contract-tests/` |
| Flyway Migration Logs | Migration output + checksums | CI logs |
| Architecture Analysis | ArchUnit / dependency report | `backend/arch-report.html` |
| AI Review Report | Per review-report-template.md | `ai/reviews/review-code-*.md` |
| Checklist Evaluation | Each CODE-XX criterion: PASS/FAIL/N/A + evidence | Code Review Checklist |
| Traceability Matrix | Code ↔ DD ↔ BD ↔ RD ↔ REQ | `docs/traceability/code-matrix.md` |

---

## 7. Blocking Conditions

| Condition | Decision |
|---|---|
| Any Critical criterion (MC-06-01 to 13, 15) = FAIL | FAIL |
| Build failing | FAIL |
| Any unit/integration test FAIL (not skipped) | FAIL |
| Secret detected | FAIL |
| SAST Critical/High finding | FAIL |
| Upstream QG-05 not PASS | BLOCKED |
| AI Review not completed or not PASS | FAIL |
| Human Approval not obtained | FAIL |

---

## 8. Decision Rules

| Decision | Conditions |
|---|---|
| **PASS** | All Critical criteria PASS + All Major criteria PASS or accepted Minor + AI Review PASS + Human Approval |
| **FAIL** | Any Critical FAIL OR Any Major FAIL (not accepted) OR AI Review FAIL |
| **BLOCKED** | Upstream not PASS OR Required inputs missing |

> **Note**: Unit tests in Code phase are allowed and required. They do not replace Test Case Gate (QG-07) or Test Execution (QG-08).

---

## 9. Exception Handling

| Exception | Handling |
|---|---|
| Test flakiness | Quarantine flaky tests; gate FAIL until stable or documented with fix plan |
| Minor lint/style deviations | Human may accept; gate PASS if no Critical/Major |
| Performance concern non-blocking | Document in tech debt; gate PASS with tracking issue |
| DD deviation discovered | Create CR for DD; gate FAIL until DD updated and re-approved |

---

## 10. Human Approval

| Requirement | Detail |
|---|---|
| Approver | Tech Lead (Backend) + Tech Lead (Frontend) + Architecture Lead |
| Scope | Specific code delivery (branch/commit range) |
| Record | Approver, timestamp, commit hashes, review link, decision, accepted Minors |
| Without Approval | Gate = FAIL, Test Case Creation cannot start |

---

## 11. Exit Conditions

| ID | Condition |
|---|---|
| EX-06-01 | Gate Decision = PASS recorded |
| EX-06-02 | Human Approval recorded |
| EX-06-03 | AI Review Report archived |
| EX-06-04 | Test Case Gate (QG-07) Entry Conditions satisfiable |
| EX-06-05 | Test Result Gate (QG-08) Entry Conditions satisfiable (parallel) |
| EX-06-06 | Traceability matrix updated: Code ↔ DD complete |
| EX-06-07 | Artifacts published (Docker images, npm packages) with version tags |

---

## 12. Next Phase Authorization

**QG-06 PASS → Authorizes Phase 7: Test Case Creation** (Test Case Gate QG-07)  
**QG-06 PASS → Also enables Phase 8: Test Execution** (Test Result Gate QG-08, parallel)

---

## 13. Traceability

| Maps To | IDs |
|---|---|
| Rules | PHASE-CODE-01 to PHASE-CODE-20, GLOBAL-SEC-01 to GLOBAL-SEC-15, GLOBAL-DB-01 to GLOBAL-DB-12, GLOBAL-ARCH-01 to GLOBAL-ARCH-10 |
| Skills | implement-code, review-code |
| Prompts | code-implementation-prompt, code-review-prompt |
| Checklists | code-review-checklist.md (CODE-01 to CODE-75) |
| Templates | traceability-matrix-template.md, review-report-template.md |
| Quality Gates | QG-05 (upstream), QG-07, QG-08 (downstream) |
| Context | design-principles.md, security-rules.md, database-rules.md |

---

## 14. Review Record

| Field | Value |
|---|---|
| Gate ID | QG-06 |
| Code Delivery ID (Branch/Commit Range) | |
| DD Version | |
| Review Date | |
| AI Reviewer | |
| AI Review Decision | PASS / FAIL |
| Human Approver | |
| Human Decision | Approve / Request Changes / Reject |
| Human Decision Date | |
| Gate Decision | PASS / FAIL / BLOCKED |
| Accepted Minors | |

---

## 15. Version History

| Version | Date | Author | Changes |
|---|---|---|---|
| 1.0 | 2026-12-07 | AI Assistant | Initial creation per approved Quality Gate Creation Plan |

---

## 16. Approval

| Role | Name | Decision | Date |
|---|---|---|---|
| Tech Lead (Backend) | | Pending | |
| Tech Lead (Frontend) | | Pending | |
| Architecture Lead | | Pending | |