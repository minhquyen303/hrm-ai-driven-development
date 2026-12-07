# Requirement Gate (QG-01)

| Metadata | Value |
| --- | --- |
| Document ID | HRM-QG-01-REQUIREMENT |
| Version | 1.0 |
| Status | **Approved — Human Approved 2026-12-07** |
| Gate ID | QG-01 |
| Phase | Phase 1: Requirement Analysis → Phase 2: Q&A Collection |
| Related Documents | [Common Gate Policy](common-gate-policy.md), [Requirement Rules](ai/rules/phases/requirement-rules.md), [Documentation Rules](ai/rules/global/documentation-rules.md), [Requirement Context](ai/context/requirement-context.md), [Requirement Template](ai/templates/requirement-template.md), [Requirement Review Checklist](ai/checklists/requirement-review-checklist.md) |
| Human Approval | minhquyen3031994 at 2026-12-07 UTC+7 (per Independent Review REVIEW-QUALITY-GATES-INDEPENDENT-2026-12-07) |

---

## 1. Objective

Confirm that Requirements are complete, accurate, unambiguous, and approved before proceeding to Q&A Collection. Requirements must be sourced from stakeholders with clear actors, scope, constraints, and success criteria.

---

## 2. Scope

Applies to each Requirement document (or Requirement set per domain). Must PASS before Q&A Gate (QG-02).

---

## 3. Entry Conditions

| ID | Condition | Verification |
|---|---|---|
| EC-01-01 | QG-00 Project Readiness Gate = PASS | Check QG-00 record |
| EC-01-02 | Stakeholder requirements gathered and documented | Requirement artifact exists |
| EC-01-03 | Requirement Template applied | Uses `ai/templates/requirement-template.md` |

---

## 4. Required Inputs

| ID | Artifact | Status Required | Location |
|---|---|---|---|
| IN-01-01 | Requirement Document(s) | Draft — Pending Review | `docs/requirements/REQ-*.md` |
| IN-01-02 | Requirement Context | Approved | `ai/context/requirement-context.md` |
| IN-01-03 | Requirement Template | Approved — In AI Review | `ai/templates/requirement-template.md` |
| IN-01-04 | Requirement Review Checklist | Approved for AI Review | `ai/checklists/requirement-review-checklist.md` |
| IN-01-05 | Requirement Rules | Approved — In AI Review | `ai/rules/phases/requirement-rules.md` |
| IN-01-06 | Documentation Rules | Approved — In AI Review | `ai/rules/global/documentation-rules.md` |
| IN-01-07 | Stakeholder Register | Current | `docs/stakeholders.md` |

---

## 5. Mandatory Criteria

| ID | Criterion | Checklist Ref | Evidence | Severity |
|---|---|---|---|---|
| MC-01-01 | **Objective Clear**: Business objective stated, measurable, achievable | REQ-01 | Requirement doc §Objective | Critical |
| MC-01-02 | **Actors Identified**: All user roles/system actors named with responsibilities | REQ-02 | Requirement doc §Actors | Critical |
| MC-01-03 | **Scope Defined**: In-scope/out-of-scope explicit; boundaries clear | REQ-03 | Requirement doc §Scope | Critical |
| MC-01-04 | **Constraints Documented**: Technical, regulatory, budget, timeline constraints | REQ-04 | Requirement doc §Constraints | Critical |
| MC-01-05 | **Success Criteria Measurable**: KPIs, acceptance metrics defined | REQ-05 | Requirement doc §Success Criteria | Critical |
| MC-01-06 | **No Invented Answers**: All requirements sourced; no AI-assumed business rules | REQ-06 | Source references traceable | Critical |
| MC-01-07 | **No Ambiguity**: Requirements specific, testable, not vague | REQ-07 | Each req has verifiable AC | Major |
| MC-01-08 | **No Conflicts**: Requirements internally consistent | REQ-08 | Cross-reference check | Major |
| MC-01-09 | **Domain Coverage**: All 5 HRM domains addressed (D01-D05) or explicitly excluded | REQ-09 | Domain mapping table | Major |
| MC-01-10 | **Non-Functional Requirements**: Performance, security, availability, usability, compliance | REQ-10 | NFR section with metrics | Major |
| MC-01-11 | **Traceability Started**: Each requirement has unique ID (REQ-XXX) | REQ-11 | ID format consistent | Major |
| MC-01-12 | **Q&A Link Prepared**: Questions identified for unclear items; Q&A template ready | QA-01 | Q&A draft or question list | Major |
| MC-01-13 | **Template Compliance**: All required sections of requirement-template.md populated | REQ-12 | Section-by-section check | Major |
| MC-01-14 | **Documentation Standards**: Naming, formatting, versioning per documentation-rules.md | REQ-13 | Lint/format check | Minor |
| MC-01-15 | **Version Control**: Requirement versioned, hash recorded, baseline ready | REQ-14 | Git commit + hash in doc | Minor |

---

## 6. Evidence Requirements

| Evidence | Format | Source |
|---|---|---|
| Requirement Document | Markdown with all sections | `docs/requirements/REQ-*.md` |
| AI Review Report | Per review-report-template.md | `ai/reviews/review-requirement-*.md` |
| Checklist Evaluation | Each REQ-XX criterion: PASS/FAIL/N/A + evidence | Requirement Review Checklist |
| Traceability Matrix (Initial) | Requirement ID → Source → Q&A (pending) | `docs/traceability/requirement-matrix.md` |
| Stakeholder Sign-off (if available) | Recorded approval | Stakeholder register |

---

## 7. Blocking Conditions

| Condition | Decision |
|---|---|
| Any Critical criterion (MC-01-01 to MC-01-06) = FAIL | FAIL |
| Requirement document missing or not using template | BLOCKED |
| Upstream QG-00 not PASS | BLOCKED |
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
| Stakeholder unavailable for clarification | Record as NEED_HUMAN; gate FAIL until answered |
| Requirement conflicts discovered | Escalate to stakeholder; create Q&A; gate FAIL until resolved |
| Minor formatting issues | Human may accept; gate PASS if no Critical/Major |
| Out-of-scope domain explicitly excluded | Document in Scope section; MC-01-09 = PASS with note |

---

## 10. Human Approval

| Requirement | Detail |
|---|---|
| Approver | Product Owner + Business Analyst Lead |
| Scope | Specific Requirement document/set version |
| Record | Approver, timestamp, version/hash, review link, decision, accepted Minors |
| Without Approval | Gate = FAIL, Q&A cannot start |

---

## 11. Exit Conditions

| ID | Condition |
|---|---|
| EX-01-01 | Gate Decision = PASS recorded |
| EX-01-02 | Human Approval recorded |
| EX-01-03 | AI Review Report archived |
| EX-01-04 | Q&A Collection Gate (QG-02) Entry Conditions satisfiable |
| EX-01-05 | Traceability matrix updated with Requirement IDs |

---

## 12. Next Phase Authorization

**QG-01 PASS → Authorizes Phase 2: Q&A Collection** (Q&A Gate QG-02)

---

## 13. Traceability

| Maps To | IDs |
|---|---|
| Rules | PHASE-REQ-01 to PHASE-REQ-15, GLOBAL-DOC-01 to GLOBAL-DOC-10 |
| Skills | analyze-requirement |
| Prompts | requirement-analysis-prompt, qa-collection-prompt |
| Checklists | requirement-review-checklist.md (REQ-01 to QA-11) |
| Templates | requirement-template.md, qa-template.md |
| Quality Gates | QG-00 (upstream), QG-02 (downstream) |
| Context | requirement-context.md |

---

## 14. Review Record

| Field | Value |
|---|---|
| Gate ID | QG-01 |
| Requirement Document ID | |
| Requirement Version/Hash | |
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
| Product Owner | | Pending | |
| Business Analyst Lead | | Pending | |