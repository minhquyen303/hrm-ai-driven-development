# Test Case Gate (QG-07)

| Metadata | Value |
| --- | --- |
| Document ID | HRM-QG-07-TEST-CASE |
| Version | 1.0 |
| Status | Draft — Pending Human Approval |
| Gate ID | QG-07 |
| Phase | Phase 7: Test Case Creation → Phase 8: Test Execution |
| Related Documents | [Common Gate Policy](common-gate-policy.md), [Testing Rules](ai/rules/phases/testing-rules.md), [Documentation Rules](ai/rules/global/documentation-rules.md), [Test Case Template](ai/templates/test-case-template.md), [Test Case Review Checklist](ai/checklists/test-case-review-checklist.md), [Requirement Context](ai/context/requirement-context.md) |

---

## 1. Objective

Confirm that Test Cases are created based on approved Requirements and Designs (not code), with complete coverage of happy paths, negative cases, boundary conditions, security, and permissions — including preconditions, test data, steps, and expected results — ready for execution.

---

## 2. Scope

Applies to Test Case suite per domain/function. Can be prepared in parallel with Code implementation but must be based on approved RD/BD/DD, not code. Must PASS before Test Execution (QG-08).

---

## 3. Entry Conditions

| ID | Condition | Verification |
|---|---|---|
| EC-07-01 | QG-03 RD Gate = PASS (minimum) | Check QG-03 record |
| EC-07-02 | QG-04 BD Gate = PASS (preferred) | Check QG-04 record |
| EC-07-03 | QG-05 DD Gate = PASS (for API/contract tests) | Check QG-05 record |
| EC-07-04 | Test Case Document exists using approved template | Uses `ai/templates/test-case-template.md` |
| EC-07-05 | Approved Requirements/Designs available | QG-03/04/05 PASS records |

---

## 4. Required Inputs

| ID | Artifact | Status Required | Location |
|---|---|---|---|
| IN-07-01 | Test Case Document(s) | Draft — Pending Review | `docs/test/cases/TC-*.md` |
| IN-07-02 | Approved Requirement Document | Approved (QG-01 PASS) | `docs/requirements/REQ-*.md` |
| IN-07-03 | Approved RD Document | Approved (QG-03 PASS) | `docs/design/rd/RD-*.md` |
| IN-07-04 | Approved BD Document | Approved (QG-04 PASS) | `docs/design/bd/BD-*.md` |
| IN-07-05 | Approved DD/OpenAPI | Approved (QG-05 PASS) | `docs/design/dd/`, `docs/api/` |
| IN-07-06 | Test Case Template | Approved — In AI Review | `ai/templates/test-case-template.md` |
| IN-07-07 | Test Case Review Checklist | Approved for AI Review | `ai/checklists/test-case-review-checklist.md` |
| IN-07-08 | Testing Rules | Approved — In AI Review | `ai/rules/phases/testing-rules.md` |
| IN-07-09 | Documentation Rules | Approved — In AI Review | `ai/rules/global/documentation-rules.md` |

---

## 5. Mandatory Criteria

| ID | Criterion | Checklist Ref | Evidence | Severity |
|---|---|---|---|---|
| MC-07-01 | **Upstream Independence**: Test cases derived from Requirements/Design, NOT from code implementation | TC-01 | No code references in test case design | Critical |
| MC-07-02 | **Requirement Coverage**: Every approved Requirement (REQ-XXX) has ≥1 test case; AC covered | TC-02 | Traceability: REQ/AC → Test Cases | Critical |
| MC-07-03 | **BD/DD Coverage**: Key business flows, rules, exceptions, API contracts, authZ scenarios covered | TC-03 | Traceability: BD Function → Test Cases | Critical |
| MC-07-04 | **Happy Path Coverage**: Primary success scenario for each function | TC-04 | Test cases marked "Happy Path" | Critical |
| MC-07-05 | **Negative Coverage**: Invalid inputs, missing data, unauthorized access, business rule violations | TC-05 | Test cases marked "Negative" | Critical |
| MC-07-06 | **Boundary Coverage**: Min/max values, edge cases, pagination limits, date boundaries | TC-06 | Test cases marked "Boundary" | Critical |
| MC-07-07 | **Security Coverage**: Injection, XSS, CSRF, authN bypass, authZ escalation, data exposure | TC-07 | Test cases marked "Security" | Critical |
| MC-07-08 | **Permission Coverage**: Admin / Manager (Managed) / Employee (Self) data scope per function | TC-08 | Test cases marked "Permission" | Critical |
| MC-07-09 | **Preconditions Defined**: System state, test data, config, dependencies per test case | TC-09 | Preconditions section populated | Major |
| MC-07-10 | **Test Data Specified**: Synthetic data, factories, fixtures; no real employee data | TC-10 | Test data section + data scripts | Major |
| MC-07-11 | **Steps Clear & Reproducible**: Step-by-step actions with exact inputs, navigation, API calls | TC-11 | Steps section: action + expected per step | Major |
| MC-07-12 | **Expected Results Verifiable**: Specific, measurable outcomes per step and overall | TC-12 | Expected Results section | Major |
| MC-07-13 | **Cleanup/Teardown**: Data cleanup, state reset, resource release per test case | TC-13 | Cleanup section | Major |
| MC-07-14 | **Traceability Complete**: REQ/AC/BR/FN ↔ Test Case ID bidirectional | TC-14 | Full traceability matrix | Major |
| MC-07-15 | **IDs & Versioning**: Each test case has unique ID (TC-XXX), version, hash | TC-15 | ID format + version in doc | Minor |
| MC-07-16 | **Template Compliance**: All required sections of test-case-template.md populated | TC-16 | Section-by-section check | Major |
| MC-07-17 | **Documentation Standards**: Naming, formatting per documentation-rules.md | TC-17 | Lint/format check | Minor |
| MC-07-18 | **Review Complete**: AI Review using test-case-review-checklist.md with findings resolved | TC-18 | AI Review report | Critical |
| MC-07-19 | **Automation Readiness**: Test cases structured for automation (data-driven, parameterized) | TC-19 | Automation tags / framework alignment | Major |

---

## 6. Evidence Requirements

| Evidence | Format | Source |
|---|---|---|
| Test Case Document(s) | Markdown per template | `docs/test/cases/TC-*.md` |
| AI Review Report | Per review-report-template.md | `ai/reviews/review-test-case-*.md` |
| Checklist Evaluation | Each TC-XX criterion: PASS/FAIL/N/A + evidence | Test Case Review Checklist |
| Traceability Matrix | REQ/AC/BR/FN ↔ Test Case ID ↔ Type (Happy/Neg/Bound/Sec/Perm) | `docs/traceability/test-case-matrix.md` |
| Test Data Scripts | SQL/TypeScript fixtures, factory definitions | `docs/test/data/` |
| Automation Mapping | Test Case ID → Automation script / framework | `docs/test/automation-map.md` |

---

## 7. Blocking Conditions

| Condition | Decision |
|---|---|
| Any Critical criterion (MC-07-01 to 08, 18) = FAIL | FAIL |
| Test cases reference code implementation | FAIL |
| Upstream QG-03 not PASS | BLOCKED |
| AI Review not completed or not PASS | FAIL |
| Human Approval not obtained | FAIL |

---

## 8. Decision Rules

| Decision | Conditions |
|---|---|
| **PASS** | All Critical criteria PASS + All Major criteria PASS or accepted Minor + AI Review PASS + Human Approval |
| **FAIL** | Any Critical FAIL OR Any Major FAIL (not accepted) OR AI Review FAIL |
| **BLOCKED** | Upstream not PASS OR Required inputs missing |

> **Note**: Test Case Gate does NOT block Unit Tests in Code Phase (QG-06). Unit tests are code-level; Test Cases are requirements/design-level.

---

## 9. Exception Handling

| Exception | Handling |
|---|---|
| Requirement changed after Test Cases written | Create CR; update Test Cases; re-review; gate FAIL until updated |
| Non-MVP functions have fewer test cases | Document scope; MC-07-02 applies to MVP requirements only |
| Minor formatting gaps | Human may accept; gate PASS if no Critical/Major |
| Automation not yet implemented | MC-07-19 = PASS if structure supports it; track separately |

---

## 10. Human Approval

| Requirement | Detail |
|---|---|
| Approver | QA Lead + Business Analyst Lead |
| Scope | Specific Test Case suite version |
| Record | Approver, timestamp, version/hash, review link, decision, accepted Minors |
| Without Approval | Gate = FAIL, Test Execution cannot start |

---

## 11. Exit Conditions

| ID | Condition |
|---|---|
| EX-07-01 | Gate Decision = PASS recorded |
| EX-07-02 | Human Approval recorded |
| EX-07-03 | AI Review Report archived |
| EX-07-04 | Test Result Gate (QG-08) Entry Conditions satisfiable |
| EX-07-05 | Traceability matrix updated: REQ/BD/DD ↔ Test Cases complete |

---

## 12. Next Phase Authorization

**QG-07 PASS → Authorizes Phase 8: Test Execution** (Test Result Gate QG-08)

---

## 13. Traceability

| Maps To | IDs |
|---|---|
| Rules | PHASE-TEST-01 to PHASE-TEST-15, GLOBAL-DOC-01 to GLOBAL-DOC-10 |
| Skills | create-test-case, review-test-case |
| Prompts | test-case-creation-prompt, test-case-review-prompt |
| Checklists | test-case-review-checklist.md (TC-01 to TC-47) |
| Templates | test-case-template.md |
| Quality Gates | QG-03/04/05 (upstream), QG-08 (downstream) |
| Context | requirement-context.md, testing-rules.md |

---

## 14. Review Record

| Field | Value |
|---|---|
| Gate ID | QG-07 |
| Test Case Suite ID | |
| Test Case Version/Hash | |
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
| QA Lead | | Pending | |
| Business Analyst Lead | | Pending | |