# BD Approval Gate (QG-04)

| Metadata | Value |
| --- | --- |
| Document ID | HRM-QG-04-BD |
| Version | 1.0 |
| Status | Draft — Pending Human Approval |
| Gate ID | QG-04 |
| Phase | Phase 4: BD Creation → Phase 5: DD Creation |
| Related Documents | [Common Gate Policy](common-gate-policy.md), [BD Rules](ai/rules/phases/bd-rules.md), [Documentation Rules](ai/rules/global/documentation-rules.md), [BD Template](ai/templates/bd-template.md), [BD Review Checklist](ai/checklists/bd-review-checklist.md), [Design Principles](ai/context/design-principles.md) |

---

## 1. Objective

Confirm that the Basic Design (BD) fully covers the approved RD with function-driven, business-first design that is human-readable, DD-ready, and passes all 17 BD Checklist categories. BD must be complete for every function: screen design, processing flow, business rules, exception handling, data design, API design, authorization, and cross-section consistency.

---

## 2. Scope

Applies to each BD document (or BD set per domain/function). Must PASS before DD Gate (QG-05).

---

## 3. Entry Conditions

| ID | Condition | Verification |
|---|---|---|
| EC-04-01 | QG-03 RD Gate = PASS | Check QG-03 record |
| EC-04-02 | BD Document exists using approved template | Uses `ai/templates/bd-template.md` |
| EC-04-03 | Approved RD available | QG-03 PASS record |
| EC-04-04 | Relevant Architecture Decisions (ADR) approved | ADR register current |

---

## 4. Required Inputs

| ID | Artifact | Status Required | Location |
|---|---|---|---|
| IN-04-01 | BD Document(s) | Draft — Pending Review | `docs/design/bd/BD-*.md` |
| IN-04-02 | Approved RD Document | Approved (QG-03 PASS) | `docs/design/rd/RD-*.md` |
| IN-04-03 | BD Template | Approved — In AI Review | `ai/templates/bd-template.md` |
| IN-04-04 | BD Review Checklist | Approved for AI Review | `ai/checklists/bd-review-checklist.md` |
| IN-04-05 | BD Rules | Approved — In AI Review | `ai/rules/phases/bd-rules.md` |
| IN-04-06 | Documentation Rules | Approved — In AI Review | `ai/rules/global/documentation-rules.md` |
| IN-04-07 | Design Principles Context | Approved | `ai/context/design-principles.md` |
| IN-04-08 | Approved ADRs | Approved | `docs/adr/*.md` |

---

## 5. Mandatory Criteria (Per BD Checklist 17 Categories)

| ID | Category | Checklist Items | Severity |
|---|---|---|---|
| MC-04-01 | **Requirement Coverage** | All RD requirements traced to BD functions; no gaps | Critical |
| MC-04-02 | **Business Accuracy** | Business logic matches stakeholder intent; no technical leakage | Critical |
| MC-04-03 | **Business Completeness** | Every function has: screen, flow, rules, exceptions, data, API, authZ | Critical |
| MC-04-04 | **Human Readability** | Non-technical stakeholders can understand; business language used | Critical |
| MC-04-05 | **Screen Design** | Wireframes/mockups for all user-facing functions; field-level detail | Critical |
| MC-04-06 | **Processing Flow** | End-to-end flow per function: main, alternate, exception; decision points | Critical |
| MC-04-07 | **Business Rules** | Rules explicit, sourced from RD, testable, with IDs (BR-XXX) | Critical |
| MC-04-08 | **Exception Handling** | Error scenarios, validation messages, recovery paths per function | Critical |
| MC-04-09 | **Data Design** | Entity details, attributes, constraints, relationships, indexes per function | Critical |
| MC-04-10 | **API Design** | Endpoints, request/response, status codes, authZ, pagination, versioning | Critical |
| MC-04-11 | **Authorization** | RBAC + Data Scope per endpoint/function; Admin/Manager/Employee matrix | Critical |
| MC-04-12 | **Cross-Section Consistency** | Screen ↔ Flow ↔ Rules ↔ Data ↔ API ↔ AuthZ all aligned | Critical |
| MC-04-13 | **Traceability** | RD ↔ BD bidirectional; function IDs traceable to REQ/BR/AC | Major |
| MC-04-14 | **DD Readiness** | DD can be created without guessing; all interfaces, data, rules specified | Critical |
| MC-04-15 | **Design Boundary** | Clear separation: what's in BD vs DD vs Code; no implementation detail in BD | Major |
| MC-04-16 | **MVP Scope** | Prioritized; MVP functions marked; deferred functions documented | Major |
| MC-04-17 | **Open Q&A** | Remaining questions documented with NEED_HUMAN; not blocking MVP | Major |

### Per-Function Field Checks (BD Rules)

Each function in BD must have:
- Function ID (FN-XXX)
- Screen Design reference
- Processing Flow (Main/Alternate/Exception)
- Business Rules (list with BR-IDs)
- Exception Handling table
- Data Design (entities touched)
- API Design (endpoints)
- Authorization (role × data scope)
- Traceability to RD REQ/BR/AC

---

## 6. Evidence Requirements

| Evidence | Format | Source |
|---|---|---|
| BD Document(s) | Markdown with all 17 categories per function | `docs/design/bd/BD-*.md` |
| AI Review Report | Per review-report-template.md | `ai/reviews/review-bd-*.md` |
| Checklist Evaluation | Each of 130+ items: PASS/FAIL/N/A + evidence | BD Review Checklist |
| Traceability Matrix | RD REQ/BR/AC ↔ BD Function ↔ Screen/Flow/Rules/Data/API/AuthZ | `docs/traceability/bd-matrix.md` |
| Screen Mockups | Wireframe images / Figma links / Mermaid | BD §Screen Design |
| Processing Flows | Mermaid / PlantUML diagrams | BD §Processing Flow |
| API Specifications | OpenAPI 3.0 snippets per endpoint | BD §API Design |
| Authorization Matrix | Role × Function × Data Scope table | BD §Authorization |

---

## 7. Blocking Conditions

| Condition | Decision |
|---|---|
| Any Critical category (MC-04-01 to 12, 14) = FAIL | FAIL |
| BD document missing or not using template | BLOCKED |
| Upstream QG-03 not PASS | BLOCKED |
| AI Review not completed or not PASS | FAIL |
| Human Approval not obtained | FAIL |
| NEED_HUMAN blocking MVP scope | FAIL |

---

## 8. Decision Rules

| Decision | Conditions |
|---|---|
| **PASS** | All Critical categories PASS + All Major categories PASS or accepted Minor + AI Review PASS + Human Approval |
| **FAIL** | Any Critical FAIL OR Any Major FAIL (not accepted) OR AI Review FAIL |
| **BLOCKED** | Upstream not PASS OR Required inputs missing |

---

## 9. Exception Handling

| Exception | Handling |
|---|---|
| BD reveals RD gap | Create CR for RD; gate FAIL until RD updated and re-approved |
| Non-MVP function incomplete | Document as deferred; MC-04-16 covers; gate PASS for MVP |
| Minor screen/flow detail gaps | Human may accept with note; gate PASS if no Critical/Major |
| Cross-section inconsistency found | Gate FAIL; fix BD, re-review |

---

## 10. Human Approval

| Requirement | Detail |
|---|---|
| Approver | Architecture Lead + Business Analyst Lead + Product Owner |
| Scope | Specific BD document/set version |
| Record | Approver, timestamp, version/hash, review link, decision, accepted Minors |
| Without Approval | Gate = FAIL, DD Creation cannot start |

---

## 11. Exit Conditions

| ID | Condition |
|---|---|
| EX-04-01 | Gate Decision = PASS recorded |
| EX-04-02 | Human Approval recorded |
| EX-04-03 | AI Review Report archived |
| EX-04-04 | DD Gate (QG-05) Entry Conditions satisfiable |
| EX-04-05 | Traceability matrix updated: RD ↔ BD complete |

---

## 12. Next Phase Authorization

**QG-04 PASS → Authorizes Phase 5: DD Creation** (DD Gate QG-05)

---

## 13. Traceability

| Maps To | IDs |
|---|---|
| Rules | PHASE-BD-01 to PHASE-BD-25, GLOBAL-DOC-01 to GLOBAL-DOC-10 |
| Skills | create-bd, review-bd |
| Prompts | bd-creation-prompt, bd-review-prompt |
| Checklists | bd-review-checklist.md (17 categories, 130+ items) |
| Templates | bd-template.md |
| Quality Gates | QG-03 (upstream), QG-05 (downstream) |
| Context | design-principles.md, requirement-context.md |

---

## 14. Review Record

| Field | Value |
|---|---|
| Gate ID | QG-04 |
| BD Document ID | |
| BD Version/Hash | |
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
| Business Analyst Lead | | Pending | |
| Product Owner | | Pending | |