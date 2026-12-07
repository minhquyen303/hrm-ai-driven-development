# Test Case Review Checklist — HRM

| Metadata | Giá trị |
|---|---|
| Document ID | TEST-CASE-REVIEW-CHECKLIST |
| Version | 1.0 |
| Status | **Approved for AI Review** |
| Related Documents | `ai/rules/phases/testing-rules.md`, `ai/rules/phases/review-rules.md`, `ai/quality-gates.md#test-case`, `ai/templates/test-case-template.md`, `ai/templates/traceability-matrix-template.md`, `ai/templates/qa-template.md`, `ai/rules/phases/requirement-rules.md`, `ai/checklists/common-review-checklist.md` |

---

## Mục đích

Checklist cho **Test Case Review Gate**. Dùng cho `create-test-case` và `review-test-case` skills. Kiểm tra Test Case và Coverage Matrix trước Execute-Test gate.

Reviewer đánh giá từng item: **PASS / FAIL / NEED_HUMAN / N/A**.

**Nguyên tắc cốt lõi**: Expected Result phải dựa trên đặc tả đã duyệt (RD/AC/BD/DD), **KHÔNG** dựa duy nhất trên hành vi Code hiện tại.

---

## 19 Review Criteria

### 1. Source Requirements & Design Approved
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| TC-01 | Source | Requirement, RD/AC, BD, DD/OpenAPI, Code baseline đã Human Approved | Test Case | `quality-gates.md#test-case` | Kiểm tra upstream approval records | All upstream approved | CRITICAL |
| TC-02 | Source | Code đã Human Approval trước khi chuyển công đoạn Test | Test Case | `quality-gates.md#code`, `testing-rules.md` | Kiểm tra Code gate approval | Code approved | CRITICAL |

### 2. Requirement Coverage
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| TC-03 | Coverage | Mọi REQ approved trong scope có ít nhất 1 Test Case mapping | Test Case | `testing-rules.md`, `traceability-matrix-template.md` | Kiểm tra Traceability Matrix | REQ → TC mapping | CRITICAL |
| TC-04 | Coverage | Mọi AC (Given/When/Then) có Test Case mapping | Test Case | `requirement-rules.md` PHASE-RD-05, `testing-rules.md` | Kiểm tra AC ↔ TC mapping | AC → TC mapping | CRITICAL |
| TC-05 | Coverage | Mọi RD Use Case có Test Case coverage | Test Case | `rd-rules.md`, `testing-rules.md` | Kiểm tra UC ↔ TC mapping | UC → TC mapping | MAJOR |
| TC-06 | Coverage | Mọi BD Function có Test Case coverage | Test Case | `bd-rules.md`, `testing-rules.md` | Kiểm tra BD Function ↔ TC mapping | BD Function → TC mapping | MAJOR |

### 3. Acceptance Criteria Coverage
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| TC-07 | AC Coverage | Happy Path: AC Given/When/Then positive scenario covered | Test Case | `requirement-rules.md` PHASE-RD-05 | Kiểm tra TC cho happy path AC | Happy path covered | CRITICAL |
| TC-08 | AC Coverage | Validation/Boundary: AC validation, boundary values covered | Test Case | `requirement-rules.md` PHASE-RD-05 | Kiểm tra TC cho validation/boundary AC | Validation/Boundary covered | MAJOR |
| TC-09 | AC Coverage | Exception: AC exception scenarios covered | Test Case | `requirement-rules.md` PHASE-RD-05 | Kiểm tra TC cho exception AC | Exception covered | MAJOR |
| TC-10 | AC Coverage | Authorization: AC authZ scenarios covered (403, data scope) | Test Case | `requirement-rules.md` PHASE-RD-05, `security-rules.md` | Kiểm tra TC cho authZ AC | AuthZ covered | CRITICAL |
| TC-11 | AC Coverage | State Transition: AC state change scenarios covered | Test Case | `requirement-rules.md` PHASE-RD-05, `rd-rules.md` PHASE-RD-12 | Kiểm tra TC cho state transition AC | State transition covered | MAJOR |

### 4. Business Rule Coverage
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| TC-12 | BR Coverage | Mọi Business Rule (RD BR + BD BR) có Test Case verify | Test Case | `rd-rules.md` PHASE-RD-04, `bd-rules.md` PHASE-BD-07 | Kiểm tra BR ↔ TC mapping | BR → TC mapping | MAJOR |
| TC-13 | BR Coverage | Validation rule test: field, condition, error message, error code | Test Case | `bd-rules.md` PHASE-BD-07 | Kiểm tra TC validation scenarios | Validation rule tested | MAJOR |
| TC-14 | BR Coverage | Permission check test: resource, action, role, data scope condition | Test Case | `bd-rules.md` PHASE-BD-07, `security-rules.md` | Kiểm tra TC permission scenarios | Permission tested | CRITICAL |
| TC-15 | BR Coverage | Exception outcome test: condition, HTTP status, error code, user message, system behavior | Test Case | `bd-rules.md` PHASE-BD-08 | Kiểm tra TC exception scenarios | Exception outcome tested | MAJOR |

### 5. Test Case Structure (per `test-case-template.md`)
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| TC-16 | Structure | Metadata: TC-ID, Title, Level, Priority, AC IDs, RD UC, BD FN, DD Component, API, Automation, Tags | Test Case | `test-case-template.md` | Kiểm tra TC metadata section | All fields present | MAJOR |
| TC-17 | Structure | TC-ID format: `TC-D{domain}-{nn}` | Test Case | `test-case-template.md`, `documentation-rules.md` | Regex check TC-ID | Format correct | MAJOR |
| TC-18 | Structure | Preconditions: System state, synthetic data, mock setup defined clearly | Test Case | `test-case-template.md`, `testing-rules.md` | Kiểm tra Preconditions section | Preconditions complete | MAJOR |
| TC-19 | Structure | Test Data: Synthetic only, data IDs, values, source defined | Test Case | `test-case-template.md`, `testing-rules.md`, `security-rules.md` | Kiểm tra Test Data section | Synthetic only, defined | CRITICAL |
| TC-20 | Structure | Test Steps: Numbered steps, Action, Expected Result, Verification Method | Test Case | `test-case-template.md` | Kiểm tra Test Steps section | Steps numbered, complete | MAJOR |
| TC-21 | Structure | Expected Result: Independent of code, Given/When/Then format, HTTP status, response structure, state changes, audit | Test Case | `test-case-template.md`, `testing-rules.md` | Kiểm tra Expected Result | Expected from spec, not code | CRITICAL |
| TC-22 | Structure | Negative/Boundary/AuthZ Cases: Separate TC or sections within TC | Test Case | `test-case-template.md`, `testing-rules.md` | Kiểm tra negative/boundary/authZ | Covered separately | MAJOR |
| TC-23 | Structure | State Transition Verification: DB state before/after, cache, session, audit log | Test Case | `test-case-template.md`, `testing-rules.md` | Kiểm tra State Verification | State verified | MAJOR |
| TC-24 | Structure | Cleanup: Rollback, clear cache, reset mocks defined | Test Case | `test-case-template.md`, `testing-rules.md` | Kiểm tra Cleanup section | Cleanup defined | MAJOR |
| TC-25 | Structure | Traceability: AC IDs, RD UC, BD FN, DD Component, Code symbols | Test Case | `test-case-template.md`, `traceability-matrix-template.md` | Kiểm tra Traceability section | Traceability complete | MAJOR |
| TC-26 | Structure | Automation Status: `Manual` / `Automated` / `Planned` — ghi rõ | Test Case | `test-case-template.md` | Kiểm tra Automation Status | Status specified | MINOR |

### 6. Test Types & Levels
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| TC-27 | Test Types | Unit Test: Service layer logic (implement-code phase) | Test Case | `testing-rules.md` | Kiểm tra unit test TCs | Unit tests exist | MAJOR |
| TC-28 | Test Types | Integration Test: Controller + Service + Repository (Testcontainers) | Test Case | `testing-rules.md` | Kiểm tra integration TCs | Integration tests exist | MAJOR |
| TC-29 | Test Types | Contract Test: Consumer-driven contract (Pact/Spring Cloud Contract) | Test Case | `testing-rules.md` | Kiểm tra contract TCs | Contract tests exist | MAJOR |
| TC-30 | Test Types | E2E Test: Critical user flows (Playwright) | Test Case | `testing-rules.md` | Kiểm tra E2E TCs | E2E tests exist | MAJOR |
| TC-31 | Test Types | Performance Test: k6 scripts for NFR targets | Test Case | `testing-rules.md`, `dd-template.md` §13 | Kiểm tra perf TCs | Perf tests exist | MINOR |
| TC-32 | Test Types | Security Test: SAST/DAST, dependency check | Test Case | `testing-rules.md`, `security-rules.md` | Kiểm tra security TCs | Security tests exist | MAJOR |

### 7. Cross-Cutting Concerns
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| TC-33 | Cross-Cutting | Permission & Data Scope: TC verify Admin/Manager/Employee scope per function | Test Case | `security-rules.md`, `bd-rules.md` PHASE-BD-11 | Kiểm tra authZ TCs | Scope verified | CRITICAL |
| TC-34 | Cross-Cutting | Security: TC for authN (login, token refresh, MFA), authZ bypass attempts | Test Case | `security-rules.md` | Kiểm tra security TCs | Security scenarios tested | CRITICAL |
| TC-35 | Cross-Cutting | Integration: Cross-domain calls, external API, message queue | Test Case | `architecture-rules.md`, `dd-rules.md` PHASE-DD-13 | Kiểm tra integration TCs | Integration tested | MAJOR |
| TC-36 | Cross-Cutting | Exception: TC for all error codes (400,401,403,404,409,422,429,500) | Test Case | `dd-rules.md` PHASE-DD-04, `security-rules.md` | Kiểm tra error TCs | Error codes tested | MAJOR |
| TC-37 | Cross-Cutting | Regression: TC for previously fixed defects | Test Case | `testing-rules.md`, `change-management-rules.md` | Kiểm tra regression TCs | Regression covered | MAJOR |

### 8. Database Migration Validation
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| TC-38 | Migration | DB change có TC validate migration up/down | Test Case | `testing-rules.md`, `database-rules.md` | Kiểm tra migration TCs | Migration tested | MAJOR |
| TC-39 | Migration | Data compatibility: existing data works after migration | Test Case | `testing-rules.md`, `database-rules.md` | Kiểm tra data compat TCs | Compat tested | MAJOR |
| TC-40 | Migration | Upgrade path: baseline → new version works | Test Case | `testing-rules.md`, `database-rules.md` | Kiểm tra upgrade TCs | Upgrade tested | MAJOR |

### 9. Coverage Matrix Review
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| TC-41 | Coverage Matrix | Coverage Matrix từ `prompt-create-test-case.md` Step 5 reviewed | Test Case | `create-test-case` skill, `test-case-template.md` | Kiểm tra Coverage Matrix file | Matrix present | MAJOR |
| TC-42 | Coverage Matrix | Mọi AC phải có ít nhất 1 TC (no GAP) | Test Case | `quality-gates.md#test-case` | Kiểm tra Matrix Gap column | No GAP | CRITICAL |
| TC-43 | Coverage Matrix | GAP → Finding Major/NEED_HUMAN | Test Case | `review-test-case` skill | Kiểm tra findings for GAP | GAP = finding | MAJOR |

### 10. Execute-Test Readiness
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| TC-44 | Readiness | All mandatory AC covered | Test Case | `quality-gates.md#test-case` | Kiểm tra TC-07 to TC-11 | Mandatory covered | CRITICAL |
| TC-45 | Readiness | No Critical/Major findings from this review | Test Case | `quality-gates.md#decision` | Kiểm tra findings | No Critical/Major | CRITICAL |
| TC-46 | Readiness | Test environment, commands, fixtures xác định | Test Case | `execute-test` skill, `test-case-template.md` | Kiểm tra TC environment info | Env defined | MAJOR |
| TC-47 | Readiness | Synthetic data available for all TCs | Test Case | `testing-rules.md`, `security-rules.md` | Kiểm tra test data availability | Data available | MAJOR |

---

## Scoring & Gate Decision

| Criteria | Result |
|---|---|
| All TC-01 to TC-47 PASS | **PASS** → Proceed to Execute-Test |
| Any FAIL | **FAIL** → Fix task (`create-test-case` with CR/Impact Analysis) → Re-review |
| Any NEED_HUMAN | **NEED_HUMAN** → Block until Human answer |

**Minor remain**: Allowed với impact documented (formatting, missing tag, wording, missing N/A reason, automation status not specified).

---

## Review Record

| Review ID | Gate | Target | Reviewer | Date | Result |
|---|---|---|---|---|---|
| REVIEW-TC-{SCOPE}-{REV} | Test Case | TC-{domain}-v{version} | {Name} | {Date} | PASS/FAIL/NEED_HUMAN |

---

## Review & Human Approval Record (Checklist)

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-TEST-CASE-REVIEW-CHECKLIST v1.0 / Draft 2026-12-07 | **PENDING** | - | - | - |