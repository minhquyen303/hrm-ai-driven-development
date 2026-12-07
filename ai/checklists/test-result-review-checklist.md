# Test Result Review Checklist — HRM

| Metadata | Giá trị |
|---|---|
| Document ID | TEST-RESULT-REVIEW-CHECKLIST |
| Version | 1.0 |
| Status | **Approved for AI Review** |
| Related Documents | `ai/rules/phases/testing-rules.md`, `ai/rules/phases/review-rules.md`, `ai/quality-gates.md#test`, `ai/quality-gates.md#test-case`, `ai/skills/execute-test/SKILL.md`, `ai/templates/test-case-template.md`, `ai/templates/review-report-template.md`, `ai/checklists/common-review-checklist.md` |

---

## Mục đích

Checklist cho **Test Result Review Gate** (sau Execute-Test). Dùng cho review kết quả thực thi test trong `execute-test` skill. Kiểm tra bằng chứng chạy test, defect record, coverage trước Deployment gate.

Reviewer đánh giá từng item: **PASS / FAIL / NEED_HUMAN / N/A**.

**Nguyên tắc**: Không đánh giá PASS nếu không có bằng chứng thực thi thực tế.

---

## 11 Review Criteria

### 1. Build Version & Test Environment
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| TR-01 | Environment | Build version (commit SHA, artifact version) ghi rõ trong report | Test Execution | `execute-test` skill, `quality-gates.md#test` | Kiểm tra Execution Report | Commit SHA + version | CRITICAL |
| TR-02 | Environment | Test Environment xác định: staging/test, isolated, synthetic data | Test Execution | `execute-test` skill, `testing-rules.md` | Kiểm tra Environment info | Env specified, isolated | CRITICAL |
| TR-03 | Environment | Dependency versions locked (package-lock.json, pom.xml) | Test Execution | `execute-test` skill Step 1 | Kiểm tra dependency lock files | Lock files present | MAJOR |
| TR-04 | Environment | Environment variables, secrets configured (không in secret ra log) | Test Execution | `execute-test` skill Step 1, `security-rules.md` | Kiểm tra env config | Secrets masked | CRITICAL |
| TR-05 | Environment | Synthetic fixtures loaded, no real data | Test Execution | `execute-test` skill Step 1, `security-rules.md` | Kiểm tra fixture data | Synthetic only | CRITICAL |

### 2. Approved Test Case Basis
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| TR-06 | Basis | Test Case/Plan đã Review PASS + Human Approved (Test Case Gate) | Test Execution | `quality-gates.md#test-case`, `execute-test` skill | Kiểm tra TC approval record | TC approved | CRITICAL |
| TR-07 | Basis | Test Case revision ghi rõ trong execution report | Test Execution | `execute-test` skill | Kiểm tra TC revision in report | TC revision recorded | MAJOR |
| TR-08 | Basis | Execution Scope rõ ràng (unit/integration/e2e, tags, filters) | Test Execution | `execute-test` skill | Kiểm tra scope in report | Scope defined | MAJOR |

### 3. Actual Result & Evidence
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| TR-09 | Evidence | Mỗi Test Case ghi kết quả: TC ID, Command, Revision, Timestamp (UTC+7), Result, Actual Result Summary, Log (masked), Exit Code | Test Execution | `execute-test` skill Step 3 | Kiểm tra Test Results Table | All fields per TC | CRITICAL |
| TR-10 | Evidence | Result Values chỉ: `PASS` / `FAIL` / `BLOCKED` / `NOT RUN` | Test Execution | `execute-test` skill Step 3 | Kiểm tra Result column | Valid values only | MAJOR |
| TR-11 | Evidence | Log output masked (no secrets, PII, sensitive data) | Test Execution | `execute-test` skill Step 3, `security-rules.md` | Kiểm tra Log column | Logs masked | CRITICAL |
| TR-12 | Evidence | Exit code recorded (0 = pass, non-zero = fail) | Test Execution | `execute-test` skill Step 3 | Kiểm tra Exit Code column | Exit codes present | MAJOR |
| TR-13 | Evidence | Timestamp UTC+7 cho mỗi TC execution | Test Execution | `execute-test` skill Step 3 | Kiểm tra Timestamp column | Timestamps present | MINOR |
| TR-14 | Evidence | Command executed ghi rõ (reproducible) | Test Execution | `execute-test` skill Step 3 | Kiểm tra Command column | Commands recorded | MAJOR |

### 4. PASS/FAIL/BLOCKED/NOT RUN Classification
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| TR-15 | Classification | PASS: Actual result matches Expected Result exactly | Test Execution | `execute-test` skill, `quality-gates.md#test` | So khớp Actual vs Expected | Match confirmed | CRITICAL |
| TR-16 | Classification | FAIL: Actual result deviates from Expected Result (product defect) | Test Execution | `execute-test` skill, `quality-gates.md#test` | So khớp Actual vs Expected | Deviation documented | CRITICAL |
| TR-17 | Classification | BLOCKED: Environment/infrastructure issue (not product defect) | Test Execution | `execute-test` skill Step 4 | Kiểm tra Defects Table | Env defect type | MAJOR |
| TR-18 | Classification | NOT RUN: Feature not implemented, scope change, dependency missing | Test Execution | `execute-test` skill Step 3 | Kiểm tra NOT RUN reason | Reason documented | MAJOR |
| TR-19 | Classification | Không tự thay đổi Expected Result để pass | Test Execution | `execute-test` skill, `testing-rules.md` | Kiểm tra Expected Result unchanged | Expected unchanged | CRITICAL |
| TR-20 | Classification | Không skip test để pass | Test Execution | `execute-test` skill, `testing-rules.md` | Kiểm tra NOT RUN reasons | No inappropriate skip | CRITICAL |

### 5. Defect Record & Analysis
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| TR-21 | Defects | Mọi FAIL có Defect Record: Defect ID, TC ID, Type (Product/Environment), Description, Affected ID, Severity, Status | Test Execution | `execute-test` skill Step 4 | Kiểm tra Defects Table | All fields per defect | CRITICAL |
| TR-22 | Defects | Product Defect: gắn Affected ID (DD Component, Code symbol) | Test Execution | `execute-test` skill Step 4 | Kiểm tra Affected ID for Product defects | Code/DD ID linked | CRITICAL |
| TR-23 | Defects | Environment Defect: ghi rõ infra/config issue, không gắn code Affected ID | Test Execution | `execute-test` skill Step 4 | Kiểm tra Environment defects | Env issue documented | MAJOR |
| TR-24 | Defects | Severity: Critical/Major/Minor per `quality-gates.md#decision` | Test Execution | `quality-gates.md#decision` | Kiểm tra Severity field | Severity assigned | MAJOR |
| TR-25 | Defects | Không sửa code/expected result/skip để pass — chỉ ghi defect | Test Execution | `execute-test` skill Step 4, `testing-rules.md` | Kiểm tra no code changes during exec | No changes during exec | CRITICAL |

### 6. Coverage Summary
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| TR-26 | Coverage | Total Test Cases, PASS, FAIL, BLOCKED, NOT RUN counts | Test Execution | `execute-test` skill Step 5 | Kiểm tra Coverage Summary table | Counts present | MAJOR |
| TR-27 | Coverage | Pass Rate = PASS / (Total - NOT RUN) * 100% | Test Execution | `execute-test` skill Step 5 | Tính toán Pass Rate | Rate calculated | MAJOR |
| TR-28 | Coverage | Code Coverage (JaCoCo/Istanbul) % ghi rõ | Test Execution | `execute-test` skill Step 5, `quality-gates.md#code` | Kiểm tra coverage report | Coverage % present | MAJOR |
| TR-29 | Coverage | Mandatory TC All Pass? (Yes/No) | Test Execution | `execute-test` skill Step 5 | Kiểm tra Mandatory TC row | Yes/No answer | CRITICAL |
| TR-30 | Coverage | Critical Defects Open count | Test Execution | `execute-test` skill Step 5 | Kiểm tra Critical Defects row | Count present | CRITICAL |
| TR-31 | Coverage | Major Defects Open count | Test Execution | `execute-test` skill Step 5 | Kiểm tra Major Defects row | Count present | MAJOR |

### 7. Unrun Tests & Regression
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| TR-32 | Unrun | NOT RUN tests: Reason, Plan to execute | Test Execution | `execute-test` skill Step 5 | Kiểm tra Risk Assessment | Reason + Plan | MAJOR |
| TR-33 | Regression | Regression test results included (nếu có) | Test Execution | `execute-test` skill, `testing-rules.md` | Kiểm tra regression section | Regression results | MAJOR |
| TR-34 | Regression | No regression introduced (existing PASS still PASS) | Test Execution | `testing-rules.md` | So khớp previous vs current | No regression | MAJOR |

### 8. AI Review of Results
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| TR-35 | AI Review | AI Review Report tạo tại `ai/reviews/test-exec-{domain}-{revision}.md` | Test Execution | `execute-test` skill Step 6 | Kiểm tra AI Review Report file | Report exists | MAJOR |
| TR-36 | AI Review | So sánh kết quả với Test Case expected results và upstream | Test Execution | `execute-test` skill Step 6 | Kiểm tra AI Review content | Comparison done | MAJOR |
| TR-37 | AI Review | Mọi FAIL có defect gắn Affected ID? | Test Execution | `execute-test` skill Step 6 | Kiểm tra AI Review | FAIL → Affected ID | CRITICAL |
| TR-38 | AI Review | Mọi BLOCKED có mitigation plan? | Test Execution | `execute-test` skill Step 6 | Kiểm tra AI Review | Mitigation plan | MAJOR |
| TR-39 | AI Review | Coverage đạt yêu cầu? | Test Execution | `execute-test` skill Step 6 | Kiểm tra AI Review | Coverage assessed | MAJOR |
| TR-40 | AI Review | Không false pass (test pass nhưng logic sai)? | Test Execution | `execute-test` skill Step 6 | Kiểm tra AI Review | No false pass | CRITICAL |

### 9. Test Execution Report Completeness
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| TR-41 | Report | Report lưu tại `tests/{domain}/{module}/test-execution-{timestamp}.md` | Test Execution | `execute-test` skill Step 7 | Kiểm tra file exists | Report file present | MAJOR |
| TR-42 | Report | Sections: Execution Metadata, Pre-Execution Verification, Test Results Table, Defects Table, Coverage & Risk Summary, AI Review Conclusion, Traceability Update, Human Approval Record Placeholder | Test Execution | `execute-test` skill Step 7 | Kiểm tra report sections | All sections present | MAJOR |
| TR-43 | Report | Traceability: TC → Build/Code → Result (Execution Result column populated) | Test Execution | `execute-test` skill Step 7, `traceability-matrix-template.md` | Kiểm tra Traceability Update | Matrix updated | MAJOR |

### 10. Conclusion Accuracy
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| TR-44 | Conclusion | Kết luận chính xác: PASS/FAIL/NEED_HUMAN dựa trên evidence | Test Execution | `quality-gates.md#test`, `quality-gates.md#decision` | Kiểm tra conclusion vs evidence | Conclusion matches evidence | CRITICAL |
| TR-45 | Conclusion | Nếu còn mandatory FAIL/BLOCKED/NOT RUN → **Chưa sẵn sàng chuyển Deployment** | Test Execution | `execute-test` skill Step 8, `quality-gates.md#test` | Kiểm tra conclusion | Blocks deployment | CRITICAL |
| TR-46 | Conclusion | Human Approval Record Placeholder 7 trường cho Deployment gate | Test Execution | `execute-test` skill Step 7, `prompt-approval-record.md` | Kiểm tra placeholder | 7 fields present | MAJOR |

### 11. Human Approval Before Deployment
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| TR-47 | Approval | Yêu cầu Human Approval cho Test Execution Report | Test Execution | `execute-test` skill Step 8, `quality-gates.md#approval` | Kiểm tra approval request | Approval requested | CRITICAL |
| TR-48 | Approval | Chờ Human Approval trước khi chuyển Deployment | Test Execution | `execute-test` skill Step 8, `quality-gates.md#deployment` | Kiểm tra gate status | Waiting for approval | CRITICAL |

---

## Scoring & Gate Decision

| Criteria | Result |
|---|---|
| All TR-01 to TR-48 PASS | **PASS** → Proceed to Deployment (after Human Approval) |
| Any FAIL | **FAIL** → Fix defects → Re-execute → Re-review |
| Any NEED_HUMAN | **NEED_HUMAN** → Block until Human answer |

**Minor remain**: Allowed với impact documented.

---

## Review Record

| Review ID | Gate | Target | Reviewer | Date | Result |
|---|---|---|---|---|---|
| REVIEW-TR-{SCOPE}-{REV} | Test Result | Test-Execution-{domain}-{timestamp} | {Name} | {Date} | PASS/FAIL/NEED_HUMAN |

---

## Review & Human Approval Record (Checklist)

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-TEST-RESULT-REVIEW-CHECKLIST v1.0 / Draft 2026-12-07 | **PENDING** | - | - | - |