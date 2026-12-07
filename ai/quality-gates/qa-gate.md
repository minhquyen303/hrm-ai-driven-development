# Q&A Gate (QG-02)

| Metadata | Value |
| --- | --- |
| Document ID | HRM-QG-02-QA |
| Version | 1.0 |
| Status | **Approved — Human Approved 2026-12-07** |
| Gate ID | QG-02 |
| Phase | Phase 2: Q&A Collection → Phase 3: RD Creation |
| Related Documents | [Common Gate Policy](common-gate-policy.md), [Requirement Rules](ai/rules/phases/requirement-rules.md), [Documentation Rules](ai/rules/global/documentation-rules.md), [Q&A Template](ai/templates/qa-template.md), [Requirement Review Checklist](ai/checklists/requirement-review-checklist.md) |
| Human Approval | minhquyen3031994 at 2026-12-07 UTC+7 (per Independent Review REVIEW-QUALITY-GATES-INDEPENDENT-2026-12-07) |

---

## 1. Objective

Confirm that all Questions blocking RD creation have been answered with sourced, approved answers, and that Impact Analysis and evidence are updated. No unanswered question may block RD in scope.

---

## 2. Scope

Applies to Q&A set linked to approved Requirements. Must PASS before RD Gate (QG-03).

---

## 3. Entry Conditions

| ID | Condition | Verification |
|---|---|---|
| EC-02-01 | QG-01 Requirement Gate = PASS | Check QG-01 record |
| EC-02-02 | Q&A Document exists using approved template | Uses `ai/templates/qa-template.md` |
| EC-02-03 | All questions from Requirement review captured | Cross-reference Requirement review findings |

---

## 4. Required Inputs

| ID | Artifact | Status Required | Location |
|---|---|---|---|
| IN-02-01 | Q&A Document | Draft — Pending Review | `docs/qa/QA-*.md` |
| IN-02-02 | Approved Requirement Document | Approved (QG-01 PASS) | `docs/requirements/REQ-*.md` |
| IN-02-03 | Q&A Template | Approved — In AI Review | `ai/templates/qa-template.md` |
| IN-02-04 | Requirement Review Checklist | Approved for AI Review | `ai/checklists/requirement-review-checklist.md` |
| IN-02-05 | Requirement Rules | Approved — In AI Review | `ai/rules/phases/requirement-rules.md` |
| IN-02-06 | Stakeholder Register | Current | `docs/stakeholders.md` |

---

## 5. Mandatory Criteria

| ID | Criterion | Checklist Ref | Evidence | Severity |
|---|---|---|---|---|
| MC-02-01 | **All Blocking Questions Answered**: No unanswered question blocks RD in scope | QA-01 | Q&A doc: all questions have Answer + Answerer | Critical |
| MC-02-02 | **Sourced Answers**: Every answer cites source (document, person, meeting, decision record) | QA-02 | Answer source column populated | Critical |
| MC-02-03 | **Answerer Authority**: Answerer identified with role; authorized for domain | QA-03 | Answerer name + role per question | Critical |
| MC-02-04 | **Affected IDs Tracked**: Each Q&A links to affected Requirement IDs | QA-04 | Traceability column: REQ-XXX | Major |
| MC-02-05 | **Evidence Updated**: Requirement evidence/impact updated per answers | QA-05 | Requirement doc revised or addendum | Major |
| MC-02-06 | **No New Ambiguity**: Answers clear, specific, do not introduce new questions | QA-06 | Review answers for clarity | Major |
| MC-02-07 | **Consistency Check**: Answers consistent with each other and approved Requirements | QA-07 | Cross-reference validation | Major |
| MC-02-08 | **Decision Recorded**: For judgment calls, human decision recorded with rationale | QA-08 | Decision log in Q&A doc | Major |
| MC-02-09 | **Template Compliance**: All required sections of qa-template.md populated | QA-09 | Section-by-section check | Major |
| MC-02-10 | **Version Control**: Q&A versioned, hash recorded | QA-10 | Git commit + hash in doc | Minor |
| MC-02-11 | **RD Readiness Confirmed**: Sufficient clarity for RD creation per RD Rules | QA-11 | RD Rules readiness criteria met | Critical |

---

## 6. Evidence Requirements

| Evidence | Format | Source |
|---|---|---|
| Q&A Document | Markdown with all questions answered | `docs/qa/QA-*.md` |
| AI Review Report | Per review-report-template.md | `ai/reviews/review-qa-*.md` |
| Checklist Evaluation | Each QA-XX criterion: PASS/FAIL/N/A + evidence | Requirement Review Checklist (QA section) |
| Updated Requirements | Revised Requirement doc or addendum | `docs/requirements/REQ-*.md` |
| Traceability Matrix | Requirement ID ↔ Q&A ID ↔ Answer | `docs/traceability/requirement-qa-matrix.md` |

---

## 7. Blocking Conditions

| Condition | Decision |
|---|---|
| Any blocking question unanswered (MC-02-01 FAIL) | FAIL |
| Any answer unsourced (MC-02-02 FAIL) | FAIL |
| Any answerer unauthorized (MC-02-03 FAIL) | FAIL |
| RD readiness not confirmed (MC-02-11 FAIL) | FAIL |
| Upstream QG-01 not PASS | BLOCKED |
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
| Stakeholder unavailable for critical answer | Record as NEED_HUMAN; gate FAIL until answered; escalate to sponsor |
| Answer introduces new question | Add to Q&A, re-evaluate; gate stays FAIL until closure |
| Minor answer clarity issues | Human may accept with note; gate PASS if no Critical/Major |
| Non-blocking question unanswered | Document as N/A with reason; does not block gate |

---

## 10. Human Approval

| Requirement | Detail |
|---|---|
| Approver | Product Owner + Business Analyst Lead |
| Scope | Specific Q&A document version linked to approved Requirements |
| Record | Approver, timestamp, version/hash, review link, decision, accepted Minors |
| Without Approval | Gate = FAIL, RD Creation cannot start |

---

## 11. Exit Conditions

| ID | Condition |
|---|---|
| EX-02-01 | Gate Decision = PASS recorded |
| EX-02-02 | Human Approval recorded |
| EX-02-03 | AI Review Report archived |
| EX-02-04 | RD Gate (QG-03) Entry Conditions satisfiable |
| EX-02-05 | Traceability matrix updated: Requirement ↔ Q&A ↔ Answer |

---

## 12. Next Phase Authorization

**QG-02 PASS → Authorizes Phase 3: RD Creation** (RD Gate QG-03)

---

## 13. Traceability

| Maps To | IDs |
|---|---|
| Rules | PHASE-REQ-16 to PHASE-REQ-20, GLOBAL-DOC-01 to GLOBAL-DOC-10 |
| Skills | analyze-requirement |
| Prompts | qa-collection-prompt, qa-resolution-prompt |
| Checklists | requirement-review-checklist.md (QA-01 to QA-11) |
| Templates | qa-template.md |
| Quality Gates | QG-01 (upstream), QG-03 (downstream) |
| Context | requirement-context.md |

---

## 14. Review Record

| Field | Value |
|---|---|
| Gate ID | QG-02 |
| Q&A Document ID | |
| Q&A Version/Hash | |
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