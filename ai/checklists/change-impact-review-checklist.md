# Change Impact Review Checklist — HRM

| Metadata | Giá trị |
|---|---|
| Document ID | CHANGE-IMPACT-REVIEW-CHECKLIST |
| Version | 1.0 |
| Status | **Approved for AI Review** |
| Related Documents | `ai/rules/global/change-management-rules.md`, `ai/rules/phases/review-rules.md`, `ai/quality-gates.md#change`, `ai/templates/change-request-template.md`, `ai/templates/impact-analysis-template.md`, `ai/skills/analyze-change-request/SKILL.md`, `ai/checklists/common-review-checklist.md` |

---

## Mục đích

Checklist cho **Change Impact Review Gate**. Dùng cho review Change Request (CR) và Impact Analysis (IA) artifacts từ `analyze-change-request` skill. Kiểm tra đầy đủ, chính xác của phân tích ảnh hưởng trước khi áp dụng thay đổi vào baseline.

Reviewer đánh giá từng item: **PASS / FAIL / NEED_HUMAN / N/A**.

---

## 13 Review Criteria

### 1. Change Request Source & Definition
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CI-01 | CR Source | CR có nguồn gốc rõ ràng: Stakeholder request, Incident, Compliance, Technical Debt, Dependency Update | Change Request | `change-management-rules.md`, `change-request-template.md` | Kiểm tra CR Source field | Source identified | MAJOR |
| CI-02 | CR Source | CR ID format: `CR-{domain}-{nn}` hoặc `CR-SYS-{nn}` cho cross-domain | Change Request | `change-management-rules.md`, `documentation-rules.md` | Regex check CR-ID | Format correct | MAJOR |
| CI-03 | CR Definition | Current Behavior mô tả chính xác (as-is) | Change Request | `change-request-template.md` | Kiểm tra Current Behavior | As-is documented | MAJOR |
| CI-04 | CR Definition | Requested Behavior mô tả chính xác (to-be) | Change Request | `change-request-template.md` | Kiểm tra Requested Behavior | To-be documented | MAJOR |
| CI-05 | CR Definition | Business Justification: lý do thay đổi, giá trị nghiệp vụ, urgency | Change Request | `change-request-template.md` | Kiểm tra Business Justification | Justification clear | MAJOR |

### 2. Scope of Change
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CI-06 | Scope | Phạm vi thay đổi xác định: Requirement, RD, BD, DD, API, Database, Code, Test, Deployment, Docs | Change Request | `change-management-rules.md`, `impact-analysis-template.md` | Kiểm tra Scope section | All affected layers listed | CRITICAL |
| CI-07 | Scope | In-Scope vs Out-of-Scope phân biệt rõ ràng | Change Request | `change-management-rules.md` | Kiểm tra In/Out Scope | Clear boundary | MAJOR |
| CI-08 | Scope | Affected Domains liệt kê (D01–D05, ALL, Cross-domain) | Change Request | `change-management-rules.md` | Kiểm tra Affected Domains | Domains listed | MAJOR |

### 3. Impact Analysis — Requirement, RD, BD, DD
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CI-09 | IA Design | Requirement ảnh hưởng: REQ-ID, loại thay đổi (Add/Modify/Remove), Q&A mới cần tạo | Impact Analysis | `impact-analysis-template.md`, `requirement-rules.md` | Kiểm tra IA Requirement section | REQ impact mapped | CRITICAL |
| CI-10 | IA Design | RD ảnh hưởng: UC-ID, AC-ID, NFR-ID, BR-ID cần cập nhật | Impact Analysis | `impact-analysis-template.md`, `rd-rules.md` | Kiểm tra IA RD section | RD impact mapped | CRITICAL |
| CI-11 | IA Design | BD ảnh hưởng: Function-ID, Screen-ID, Flow-ID, Business Rule, API Overview, Data Design, AuthZ | Impact Analysis | `impact-analysis-template.md`, `bd-rules.md` | Kiểm tra IA BD section | BD impact mapped | CRITICAL |
| CI-12 | IA Design | DD ảnh hưởng: Component-ID, Method, OpenAPI operation, Schema, Migration, Validation, AuthZ, Error Handling | Impact Analysis | `impact-analysis-template.md`, `dd-rules.md` | Kiểm tra IA DD section | DD impact mapped | CRITICAL |

### 4. Impact Analysis — API, Database, Code, Test
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CI-13 | IA Technical | API Changes: Breaking vs Non-breaking, versioning strategy, consumer impact | Impact Analysis | `impact-analysis-template.md`, `dd-rules.md` PHASE-DD-04 | Kiểm tra IA API section | Breaking/Non-breaking classified | CRITICAL |
| CI-14 | IA Technical | Database Changes: Schema changes (DDL), Migration complexity, Data migration, Downtime estimate | Impact Analysis | `impact-analysis-template.md`, `database-rules.md` | Kiểm tra IA Database section | DB changes detailed | CRITICAL |
| CI-15 | IA Technical | Code Changes: Files/Symbols affected, New files, Deleted files, Refactor scope | Impact Analysis | `impact-analysis-template.md`, `coding-rules.md` | Kiểm tra IA Code section | Code impact mapped | MAJOR |
| CI-16 | IA Technical | Test Changes: TCs to add/update/remove, Regression test scope, Test environment changes | Impact Analysis | `impact-analysis-template.md`, `testing-rules.md` | Kiểm tra IA Test section | Test impact mapped | MAJOR |
| CI-17 | IA Technical | Deployment Changes: Infra config, CI/CD pipeline, Secrets, Runbook updates | Impact Analysis | `impact-analysis-template.md`, `deployment-rules.md` | Kiểm tra IA Deployment section | Deploy impact mapped | MAJOR |

### 5. Cross-Domain Dependencies
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CI-18 | Cross-Domain | Cross-domain dependencies identified: Consumer domains, Interface contracts, Sequence | Impact Analysis | `impact-analysis-template.md`, `architecture-rules.md` | Kiểm tra IA Cross-Domain section | Dependencies mapped | CRITICAL |
| CI-19 | Cross-Domain | Interface contract changes: Breaking/Non-breaking, Versioning, Migration path | Impact Analysis | `impact-analysis-template.md`, `dd-rules.md` PHASE-DD-13 | Kiểm tra Interface Changes | Contract changes classified | CRITICAL |
| CI-20 | Cross-Domain | Data Scope impact: Admin/Manager/Employee scope changes per domain | Impact Analysis | `impact-analysis-template.md`, `security-rules.md` | Kiểm tra Data Scope Impact | Scope impact assessed | CRITICAL |

### 6. Security & Deployment Impact
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CI-21 | Security | Security Impact: AuthN/AuthZ changes, Data classification, Encryption, Audit, Compliance | Impact Analysis | `impact-analysis-template.md`, `security-rules.md` | Kiểm tra IA Security section | Security impact assessed | CRITICAL |
| CI-22 | Security | Vulnerability introduction risk: New dependencies, Code patterns, Config changes | Impact Analysis | `impact-analysis-template.md`, `security-rules.md` | Kiểm tra Vulnerability Risk | Risk assessed | MAJOR |
| CI-23 | Deployment | Deployment Impact: Rollback complexity, Migration order, Downtime, Blue/Green vs Rolling | Impact Analysis | `impact-analysis-template.md`, `deployment-rules.md` | Kiểm tra IA Deployment Impact | Deploy impact assessed | MAJOR |

### 7. Risk Assessment & Mitigation
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CI-24 | Risk | Risk Identification: Technical, Business, Schedule, Resource, Compliance risks | Impact Analysis | `impact-analysis-template.md`, `change-management-rules.md` | Kiểm tra Risk Assessment | Risks identified | MAJOR |
| CI-25 | Risk | Risk Level: Critical/High/Medium/Low per risk | Impact Analysis | `impact-analysis-template.md`, `quality-gates.md#decision` | Kiểm tra Risk Levels | Levels assigned | MAJOR |
| CI-26 | Mitigation | Mitigation Strategy per risk: Avoid, Mitigate, Transfer, Accept | Impact Analysis | `impact-analysis-template.md` | Kiểm tra Mitigation Strategies | Strategies defined | MAJOR |
| CI-27 | Mitigation | Contingency Plan: Rollback, Hotfix, Communication, Stakeholder notification | Impact Analysis | `impact-analysis-template.md`, `deployment-rules.md` | Kiểm tra Contingency Plan | Plan defined | MAJOR |

### 8. Update Order & Sequence
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CI-28 | Sequence | Thứ tự cập nhật artifact: Requirement → Q&A → RD → BD → DD → Code → Test → Deployment | Impact Analysis | `change-management-rules.md`, `impact-analysis-template.md` | Kiểm tra Update Sequence | Correct order | CRITICAL |
| CI-29 | Sequence | Parallel vs Sequential tasks identified | Impact Analysis | `impact-analysis-template.md` | Kiểm tra Parallel Tasks | Parallelism noted | MINOR |
| CI-30 | Sequence | Dependencies giữa tasks: blocking, prerequisite | Impact Analysis | `impact-analysis-template.md` | Kiểm tra Task Dependencies | Dependencies mapped | MAJOR |

### 9. Regression Test Strategy
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CI-31 | Regression | Regression Test Scope: Affected TCs, Related TCs, Full suite | Impact Analysis | `impact-analysis-template.md`, `testing-rules.md` | Kiểm tra Regression Scope | Scope defined | MAJOR |
| CI-32 | Regression | Regression Test Execution: When (pre-merge, post-deploy), Environment, Criteria | Impact Analysis | `impact-analysis-template.md` | Kiểm tra Regression Execution | Execution plan | MAJOR |
| CI-33 | Regression | Performance Regression: Baseline comparison, Thresholds | Impact Analysis | `impact-analysis-template.md`, `dd-template.md` §13 | Kiểm tra Perf Regression | Perf baseline defined | MINOR |

### 10. Approved Change Scope
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CI-34 | Approval | Approved Change Scope: Chỉ áp dụng thay đổi trong scope đã Human Approve | Impact Analysis | `change-management-rules.md`, `quality-gates.md#approval` | Kiểm tra Approved Scope | Scope matches approval | CRITICAL |
| CI-35 | Approval | No scope creep: Implementation không mở rộng ngoài approved scope | Impact Analysis | `change-management-rules.md` | So khớp Implementation vs Approved | No creep | CRITICAL |

### 11. Traceability Before & After Change
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CI-36 | Traceability | Traceability Matrix cập nhật: Requirement → RD → BD → DD → Code → Test → Deployment (trước và sau) | Impact Analysis | `impact-analysis-template.md`, `traceability-matrix-template.md` | Kiểm tra Traceability Matrix | Matrix updated | MAJOR |
| CI-37 | Traceability | Version bump: Artifact versions tăng cho affected artifacts | Impact Analysis | `documentation-rules.md`, `impact-analysis-template.md` | Kiểm tra Version Bump | Versions incremented | MAJOR |
| CI-38 | Traceability | Change Log entry: CR-ID, Date, Author, Summary, Affected Artifacts | Impact Analysis | `change-management-rules.md`, `decision-log.md` | Kiểm tra Change Log | Log entry present | MINOR |

### 12. Q&A for Unresolved Decisions
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CI-39 | Q&A | Q&A mới được tạo cho decisions chưa resolved trong IA | Impact Analysis | `impact-analysis-template.md`, `qa-template.md` | Kiểm tra New Q&As | Q&As created | MAJOR |
| CI-40 | Q&A | Q&A blocking scope: Status = Confirmed trước khi implement | Impact Analysis | `quality-gates.md#qa` | Kiểm tra Q&A Status | Blocking Q&As Confirmed | CRITICAL |

### 13. No Baseline Edit During Analysis
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CI-41 | Process | Không edit baseline artifacts trong lúc phân tích (chỉ tạo IA, Q&A, CR proposal) | Impact Analysis | `quality-gates.md#failure` #2, `change-management-rules.md` | Kiểm tra git status baseline | Baseline unchanged | CRITICAL |
| CI-42 | Process | IA, Q&A, CR proposal là artifacts riêng biệt, không ghi đè baseline | Impact Analysis | `change-management-rules.md` | Kiểm tra artifact separation | Separate artifacts | MAJOR |

---

## Scoring & Gate Decision

| Criteria | Result |
|---|---|
| All CI-01 to CI-42 PASS | **PASS** → Human Approval Change Proposal → Implement per sequence |
| Any FAIL | **FAIL** → Fix IA/CR → Re-review |
| Any NEED_HUMAN | **NEED_HUMAN** → Block until Human answer |

**Minor remain**: Allowed với impact documented.

---

## Review Record

| Review ID | Gate | Target | Reviewer | Date | Result |
|---|---|---|---|---|---|
| REVIEW-CR-IA-{SCOPE}-{REV} | Change Impact | CR-{domain}-{nn} + IA-{domain}-{nn} | {Name} | {Date} | PASS/FAIL/NEED_HUMAN |

---

## Review & Human Approval Record (Checklist)

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-CHANGE-IMPACT-REVIEW-CHECKLIST v1.0 / Draft 2026-12-07 | **PENDING** | - | - | - |