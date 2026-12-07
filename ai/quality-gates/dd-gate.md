# DD Approval Gate (QG-05)

| Metadata | Value |
| --- | --- |
| Document ID | HRM-QG-05-DD |
| Version | 1.0 |
| Status | Draft — Pending Human Approval |
| Gate ID | QG-05 |
| Phase | Phase 5: DD Creation → Phase 6: Code Implementation |
| Related Documents | [Common Gate Policy](common-gate-policy.md), [DD Rules](ai/rules/phases/dd-rules.md), [Documentation Rules](ai/rules/global/documentation-rules.md), [DD Template](ai/templates/dd-template.md), [DD Review Checklist](ai/checklists/dd-review-checklist.md), [Security Rules](ai/rules/global/security-rules.md), [Database Rules](ai/rules/global/database-rules.md) |

---

## 1. Objective

Confirm that the Detailed Design (DD) / OpenAPI Specification is consistent with approved RD/BD, and contains precise, implementable specifications for: components, interfaces, logic, API contracts, database schema, migrations, validation, security, and frontend contracts — such that developers can implement without guessing.

---

## 2. Scope

Applies to each DD document / OpenAPI spec (or DD set per domain/component). Must PASS before Code Gate (QG-06).

---

## 3. Entry Conditions

| ID | Condition | Verification |
|---|---|---|
| EC-05-01 | QG-04 BD Gate = PASS | Check QG-04 record |
| EC-05-02 | DD Document/OpenAPI exists using approved template | Uses `ai/templates/dd-template.md` |
| EC-05-03 | Approved BD available | QG-04 PASS record |
| EC-05-04 | Architecture decisions (ADR) approved | ADR register current |

---

## 4. Required Inputs

| ID | Artifact | Status Required | Location |
|---|---|---|---|
| IN-05-01 | DD Document(s) / OpenAPI Spec | Draft — Pending Review | `docs/design/dd/DD-*.md`, `docs/api/openapi.yaml` |
| IN-05-02 | Approved BD Document | Approved (QG-04 PASS) | `docs/design/bd/BD-*.md` |
| IN-05-03 | DD Template | Approved — In AI Review | `ai/templates/dd-template.md` |
| IN-05-04 | DD Review Checklist | Approved for AI Review | `ai/checklists/dd-review-checklist.md` |
| IN-05-05 | DD Rules | Approved — In AI Review | `ai/rules/phases/dd-rules.md` |
| IN-05-06 | Documentation Rules | Approved — In AI Review | `ai/rules/global/documentation-rules.md` |
| IN-05-07 | Security Rules | Approved — In AI Review | `ai/rules/global/security-rules.md` |
| IN-05-08 | Database Rules | Approved — In AI Review | `ai/rules/global/database-rules.md` |
| IN-05-09 | Approved ADRs | Approved | `docs/adr/*.md` |

---

## 5. Mandatory Criteria

| ID | Criterion | Checklist Ref | Evidence | Severity |
|---|---|---|---|---|
| MC-05-01 | **RD/BD Consistency**: DD matches approved RD/BD; no deviation without CR | DD-01 | Traceability: BD Function → DD Component/API/DB | Critical |
| MC-05-02 | **Component Design Complete**: All components identified with responsibilities, boundaries, dependencies | DD-02 | Component diagram + descriptions | Critical |
| MC-05-03 | **Interface Contracts Precise**: All internal/external interfaces defined: params, returns, errors, timeouts | DD-03 | Interface specification tables | Critical |
| MC-05-04 | **Logic Specification Implementable**: Business logic algorithms, state machines, workflows detailed enough to code | DD-04 | Pseudocode / decision tables / state diagrams | Critical |
| MC-05-05 | **API Contract Complete**: OpenAPI 3.0 spec matches BD API Design; all endpoints, schemas, examples | DD-05 | OpenAPI file validation | Critical |
| MC-05-06 | **Database Design Precise**: Tables, columns, types, constraints, indexes, FKs, partitions per BD Data Design | DD-06 | ERD + DDL (Flyway migration) | Critical |
| MC-05-07 | **Migration Design Ready**: Flyway migrations versioned, ordered, reversible, tested | DD-07 | Migration files + checksum | Critical |
| MC-05-08 | **Validation Rules Explicit**: Input validation, business rule enforcement, error codes per field/endpoint | DD-08 | Validation specification tables | Critical |
| MC-05-09 | **Authorization Enforcement**: RBAC + Data Scope enforced at API/service layer; token_version for revocation | DD-09 | AuthZ decision points in logic | Critical |
| MC-05-10 | **Security Controls Defined**: AuthN (JWT HS256 30min), BCrypt cost=12, secrets management, audit logging | DD-10 | Security section + config | Critical |
| MC-05-11 | **Error Handling Strategy**: Error codes, messages, HTTP status mapping, retry, circuit breaker, fallback | DD-11 | Error handling specification | Major |
| MC-05-12 | **State Management**: Transaction boundaries, concurrency control (optimistic/pessimistic), saga/orchestration | DD-12 | Transaction / concurrency spec | Major |
| MC-05-13 | **Frontend Contract**: Component props, state, API client types, React Query keys, form validation | DD-13 | FE-DD alignment doc | Major |
| MC-05-14 | **Observability Design**: Logging (structured), metrics, tracing, health checks, audit trail | DD-14 | Observability section | Major |
| MC-05-15 | **Performance Targets**: Response time, throughput, query plans, caching strategy, pagination limits | DD-15 | Performance spec with numbers | Major |
| MC-05-16 | **No Guessing Required**: Developer can implement any component without asking "how?" | DD-16 | Implementation readiness review | Critical |
| MC-05-17 | **Traceability Bidirectional**: BD Function ↔ DD Component/API/DB/Migration/Validation/AuthZ/FE | DD-17 | Full traceability matrix | Major |
| MC-05-18 | **Template Compliance**: All required sections of dd-template.md populated | DD-18 | Section-by-section check | Major |
| MC-05-19 | **Documentation Standards**: Naming, formatting, versioning per documentation-rules.md | DD-19 | Lint/format check | Minor |
| MC-05-20 | **Version Control**: DD versioned, hash recorded, OpenAPI spec versioned | DD-20 | Git commit + hash in doc | Minor |

---

## 6. Evidence Requirements

| Evidence | Format | Source |
|---|---|---|
| DD Document(s) | Markdown with all sections | `docs/design/dd/DD-*.md` |
| OpenAPI Specification | YAML/JSON, OpenAPI 3.0 valid | `docs/api/openapi.yaml` |
| AI Review Report | Per review-report-template.md | `ai/reviews/review-dd-*.md` |
| Checklist Evaluation | Each DD-XX criterion: PASS/FAIL/N/A + evidence | DD Review Checklist |
| Traceability Matrix | BD Function ↔ DD Component/API/DB/Migration/Validation/AuthZ/FE | `docs/traceability/dd-matrix.md` |
| Component Diagram | Mermaid / PlantUML / C4 | DD §Component Design |
| Database ERD + DDL | Diagram + Flyway SQL files | DD §Database Design + `backend/db/migration/` |
| Migration Files | Flyway SQL (V1__, V2__, etc.) | `backend/db/migration/` |
| API Contract Validation | `swagger-codegen` / `openapi-generator` output | CI validation |
| FE Contract Doc | TypeScript interfaces, React Query hooks | DD §Frontend Contract |

---

## 7. Blocking Conditions

| Condition | Decision |
|---|---|
| Any Critical criterion (MC-05-01 to 10, 16) = FAIL | FAIL |
| DD/OpenAPI missing or not using template | BLOCKED |
| Upstream QG-04 not PASS | BLOCKED |
| Flyway migration invalid or missing | FAIL |
| OpenAPI spec invalid | FAIL |
| AI Review not completed or not PASS | FAIL |
| Human Approval not obtained | FAIL |

---

## 8. Decision Rules

| Decision | Conditions |
|---|---|
| **PASS** | All Critical criteria PASS + All Major criteria PASS or accepted Minor + AI Review PASS + Human Approval |
| **FAIL** | Any Critical FAIL OR Any Major FAIL (not accepted) OR AI Review FAIL |
| **BLOCKED** | Upstream not PASS OR Required inputs missing |

---

## 9. Exception Handling

| Exception | Handling |
|---|---|
| DD reveals BD gap | Create CR for BD; gate FAIL until BD updated and re-approved |
| Technical decision not in BD | Document in DD with ADR reference; gate PASS if ADR approved |
| Minor spec ambiguity | Human may accept with note; gate PASS if no Critical/Major |
| Performance targets provisional | Mark as provisional; track in NFR register; gate PASS |

---

## 10. Human Approval

| Requirement | Detail |
|---|---|
| Approver | Architecture Lead + Tech Lead (Backend) + Tech Lead (Frontend) |
| Scope | Specific DD document/OpenAPI spec version |
| Record | Approver, timestamp, version/hash, review link, decision, accepted Minors |
| Without Approval | Gate = FAIL, Code Implementation cannot start |

---

## 11. Exit Conditions

| ID | Condition |
|---|---|
| EX-05-01 | Gate Decision = PASS recorded |
| EX-05-02 | Human Approval recorded |
| EX-05-03 | AI Review Report archived |
| EX-05-04 | Code Gate (QG-06) Entry Conditions satisfiable |
| EX-05-05 | Traceability matrix updated: BD ↔ DD complete |
| EX-05-06 | Flyway migrations validated and ready |
| EX-05-07 | OpenAPI spec published for FE consumption |

---

## 12. Next Phase Authorization

**QG-05 PASS → Authorizes Phase 6: Code Implementation** (Code Gate QG-06)

---

## 13. Traceability

| Maps To | IDs |
|---|---|
| Rules | PHASE-DD-01 to PHASE-DD-20, GLOBAL-SEC-01 to GLOBAL-SEC-15, GLOBAL-DB-01 to GLOBAL-DB-12 |
| Skills | create-dd, review-dd |
| Prompts | dd-creation-prompt, dd-review-prompt |
| Checklists | dd-review-checklist.md (DD-01 to DD-58) |
| Templates | dd-template.md |
| Quality Gates | QG-04 (upstream), QG-06 (downstream) |
| Context | design-principles.md, security-rules.md, database-rules.md |

---

## 14. Review Record

| Field | Value |
|---|---|
| Gate ID | QG-05 |
| DD Document ID | |
| DD Version/Hash | |
| OpenAPI Version | |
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
| Architecture Lead | | Pending | |
| Tech Lead (Backend) | | Pending | |
| Tech Lead (Frontend) | | Pending | |