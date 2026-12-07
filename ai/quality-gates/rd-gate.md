# RD Approval Gate (QG-03)

| Metadata | Value |
| --- | --- |
| Document ID | HRM-QG-03-RD |
| Version | 1.0 |
| Status | **Approved — Human Approved 2026-12-07** |
| Gate ID | QG-03 |
| Phase | Phase 3: RD Creation → Phase 4: BD Creation |
| Related Documents | [Common Gate Policy](common-gate-policy.md), [Requirement Rules](ai/rules/phases/requirement-rules.md), [Documentation Rules](ai/rules/global/documentation-rules.md), [RD Template](ai/templates/rd-template.md), [RD Review Checklist](ai/checklists/rd-review-checklist.md), [Requirement Context](ai/context/requirement-context.md) |
| Human Approval | minhquyen3031994 at 2026-12-07 UTC+7 (per Independent Review REVIEW-QUALITY-GATES-INDEPENDENT-2026-12-07) |

---

## 1. Objective

Confirm that the Requirements Definition (RD) completely and accurately reflects approved Requirements and Q&A, with testable Acceptance Criteria, complete Use Cases, Business Rules, Data/Permission scope, and NFRs — sufficient for BD creation without guessing.

---

## 2. Scope

Applies to each RD document (or RD set per domain). Must PASS before BD Gate (QG-04).

---

## 3. Entry Conditions

| ID | Condition | Verification |
|---|---|---|
| EC-03-01 | QG-02 Q&A Gate = PASS | Check QG-02 record |
| EC-03-02 | RD Document exists using approved template | Uses `ai/templates/rd-template.md` |
| EC-03-03 | Approved Requirements and Q&A available | QG-01 + QG-02 PASS records |

---

## 4. Required Inputs

| ID | Artifact | Status Required | Location |
|---|---|---|---|
| IN-03-01 | RD Document(s) | Draft — Pending Review | `docs/design/rd/RD-*.md` |
| IN-03-02 | Approved Requirement Document | Approved (QG-01 PASS) | `docs/requirements/REQ-*.md` |
| IN-03-03 | Approved Q&A Document | Approved (QG-02 PASS) | `docs/qa/QA-*.md` |
| IN-03-04 | RD Template | Approved — In AI Review | `ai/templates/rd-template.md` |
| IN-03-05 | RD Review Checklist | Approved for AI Review | `ai/checklists/rd-review-checklist.md` |
| IN-03-06 | Requirement Rules | Approved — In AI Review | `ai/rules/phases/requirement-rules.md` |
| IN-03-07 | Documentation Rules | Approved — In AI Review | `ai/rules/global/documentation-rules.md` |
| IN-03-08 | Design Principles Context | Approved | `ai/context/design-principles.md` |

---

## 5. Mandatory Criteria

| ID | Criterion | Checklist Ref | Evidence | Severity |
|---|---|---|---|---|
| MC-03-01 | **Requirement Coverage**: Every approved Requirement addressed in RD (traceable) | RD-01 | Traceability matrix: REQ → RD sections | Critical |
| MC-03-02 | **Q&A Resolution**: All Q&A answers reflected; no open questions blocking design | RD-02 | Cross-ref Q&A → RD decisions | Critical |
| MC-03-03 | **Use Cases Complete**: All primary/alternate/exception flows for each function | RD-03 | Use Case diagrams + descriptions | Critical |
| MC-03-04 | **Business Rules Explicit**: Every rule stated, sourced, testable, with IDs (BR-XXX) | RD-04 | Business Rules section | Critical |
| MC-03-05 | **Data Scope Defined**: Entities, attributes, relationships, constraints per domain | RD-05 | Data Dictionary / ERD | Critical |
| MC-03-06 | **Permission Scope Defined**: RBAC + Data Scope per role (Admin/Manager/Employee) | RD-06 | Authorization matrix | Critical |
| MC-03-07 | **Main Flow Documented**: Happy path for each use case with step-by-step | RD-07 | Flow descriptions / sequence diagrams | Major |
| MC-03-08 | **Exception Flows Documented**: Error cases, edge cases, rollback scenarios | RD-08 | Exception flow descriptions | Major |
| MC-03-09 | **AC Testable**: Each Acceptance Criteria verifiable, specific, measurable (Given/When/Then) | RD-09 | AC format compliance check | Critical |
| MC-03-10 | **NFR Specified**: Performance, security, availability, scalability, compliance with metrics | RD-10 | NFR table with targets | Major |
| MC-03-11 | **No Inferred Requirements**: Nothing added not in approved Req/Q&A | RD-11 | Gap analysis: RD vs Req/Q&A | Critical |
| MC-03-12 | **Sufficient for BD**: BD can be created without guessing; all interfaces/data flows defined | RD-12 | BD Readiness assessment | Critical |
| MC-03-13 | **Traceability Bidirectional**: REQ ↔ Q&A ↔ RD ↔ AC ↔ BR ↔ Data ↔ Permissions | RD-13 | Full traceability matrix | Major |
| MC-03-14 | **Template Compliance**: All required sections of rd-template.md populated | RD-14 | Section-by-section check | Major |
| MC-03-15 | **Documentation Standards**: Naming, formatting, versioning per documentation-rules.md | RD-15 | Lint/format check | Minor |
| MC-03-16 | **Version Control**: RD versioned, hash recorded, baseline ready | RD-16 | Git commit + hash in doc | Minor |
| MC-03-17 | **Review Report Complete**: AI Review using rd-review-checklist.md with findings | RD-17 | Review report per template | Major |
| MC-03-18 | **Cross-Domain Consistency**: No conflicts between domain RDs (D01-D05) | RD-18 | Cross-domain review | Major |

---

## 6. Evidence Requirements

| Evidence | Format | Source |
|---|---|---|
| RD Document(s) | Markdown with all sections | `docs/design/rd/RD-*.md` |
| AI Review Report | Per review-report-template.md | `ai/reviews/review-rd-*.md` |
| Checklist Evaluation | Each RD-XX criterion: PASS/FAIL/N/A + evidence | RD Review Checklist |
| Traceability Matrix | REQ ↔ Q&A ↔ RD ↔ AC ↔ BR ↔ Data ↔ Perm | `docs/traceability/rd-matrix.md` |
| Use Case Diagrams | PlantUML / Mermaid / Image | Embedded or linked in RD |
| Data Dictionary / ERD | Markdown table / Diagram | RD §Data Design |
| Authorization Matrix | Role × Function × Data Scope table | RD §Permission Scope |

---

## 7. Blocking Conditions

| Condition | Decision |
|---|---|
| Any Critical criterion (MC-03-01, 02, 03, 04, 05, 06, 09, 11, 12) = FAIL | FAIL |
| RD document missing or not using template | BLOCKED |
| Upstream QG-01 or QG-02 not PASS | BLOCKED |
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
| RD introduces design decision not in Req | Create CR or Q&A; gate FAIL until resolved |
| Cross-domain inconsistency found | Escalate to Architecture Lead; gate FAIL until resolved |
| Minor formatting/template gaps | Human may accept; gate PASS if no Critical/Major |
| NFR targets tentative | Document as assumptions; gate PASS if marked and tracked |

---

## 10. Human Approval

| Requirement | Detail |
|---|---|
| Approver | Architecture Lead + Business Analyst Lead |
| Scope | Specific RD document/set version |
| Record | Approver, timestamp, version/hash, review link, decision, accepted Minors |
| Without Approval | Gate = FAIL, BD Creation cannot start |

---

## 11. Exit Conditions

| ID | Condition |
|---|---|
| EX-03-01 | Gate Decision = PASS recorded |
| EX-03-02 | Human Approval recorded |
| EX-03-03 | AI Review Report archived |
| EX-03-04 | BD Gate (QG-04) Entry Conditions satisfiable |
| EX-03-05 | Traceability matrix updated: REQ ↔ Q&A ↔ RD ↔ AC ↔ BR |

---

## 12. Next Phase Authorization

**QG-03 PASS → Authorizes Phase 4: BD Creation** (BD Gate QG-04)

---

## 13. Traceability

| Maps To | IDs |
|---|---|
| Rules | PHASE-REQ-21 to PHASE-REQ-35, GLOBAL-DOC-01 to GLOBAL-DOC-10 |
| Skills | create-rd, review-rd |
| Prompts | rd-creation-prompt, rd-review-prompt |
| Checklists | rd-review-checklist.md (RD-01 to RD-54) |
| Templates | rd-template.md |
| Quality Gates | QG-02 (upstream), QG-04 (downstream) |
| Context | requirement-context.md, design-principles.md |

---

## 14. Review Record

| Field | Value |
|---|---|
| Gate ID | QG-03 |
| RD Document ID | |
| RD Version/Hash | |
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