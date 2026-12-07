# Common Review Checklist — HRM

| Metadata | Giá trị |
|---|---|
| Document ID | COMMON-REVIEW-CHECKLIST |
| Version | 1.0 |
| Status | **Approved for AI Review** |
| Related Documents | `ai/rules/global/project-rules.md`, `ai/rules/global/documentation-rules.md`, `ai/rules/phases/review-rules.md`, `ai/quality-gates.md#common`, `ai/templates/review-report-template.md`, `ai/templates/traceability-matrix-template.md` |

---

## Mục đích

Checklist chung áp dụng cho **tất cả các Review Gate**. Được sử dụng kết hợp với checklist riêng của từng công đoạn (Requirement, RD, BD, DD, Code, Test Case, Test Result, Deployment, Change Impact, Traceability).

Reviewer đánh giá từng item: **PASS / FAIL / NEED_HUMAN / N/A**.

---

## 11 Review Criteria

### 1. Document Metadata, Version & Status
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CMN-01 | Metadata | Document ID, Version, Status có trong frontmatter | All artifacts | `documentation-rules.md` | Kiểm tra frontmatter YAML | Frontmatter đầy đủ 3 trường | MAJOR |
| CMN-02 | Metadata | Version tuân thủ semantic versioning (MAJOR.MINOR.PATCH) | All artifacts | `documentation-rules.md` | So khớp regex `^\d+\.\d+\.\d+$` | Version format đúng | MINOR |
| CMN-03 | Metadata | Status là một trong: Draft, Approved — In AI Review, Approved — Baseline, Deprecated | All artifacts | `project-rules.md` | Kiểm tra giá trị status | Status hợp lệ | MAJOR |

### 2. Template & Rules Compliance
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CMN-04 | Compliance | Artifact tuân thủ template bắt buộc của công đoạn | All artifacts | `documentation-rules.md`, templates/* | Đối chiếu từng section/template | Mọi required section có mặt | MAJOR |
| CMN-05 | Compliance | Không vi phạm rule global/phase-specific | All artifacts | `ai/rules/**/*.md` | Kiểm tra từng rule áp dụng | Không vi phạm rule nào | CRITICAL |
| CMN-06 | Compliance | Self-check đã được ký bởi Creator (nếu có yêu cầu) | RD, BD, DD, Code | Phase rules (PHASE-RD-15, PHASE-BD-15, PHASE-DD-17) | Kiểm tra frontmatter/sign-off | Self-check present | MAJOR |

### 3. Source Information Accuracy
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CMN-07 | Accuracy | Tham chiếu upstream (ID, version, path) chính xác | All artifacts | `quality-gates.md#common` | So khớp với artifact upstream | Upstream IDs/versions khớp | CRITICAL |
| CMN-08 | Accuracy | Không tham chiếu artifact chưa approve/không tồn tại | All artifacts | `review-rules.md` PHASE-REVIEW-11 | Kiểm tra mọi reference | Chỉ tham chiếu approved artifacts | MAJOR |
| CMN-09 | Accuracy | Dữ liệu synthetic/example không dùng dữ liệu nhân sự thật | All artifacts | `security-rules.md`, `database-rules.md` | Scan content | Không có PII/real data | CRITICAL |

### 4. Scope Definition
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CMN-10 | Scope | Phạm vi (Domain, Function, UC) được định nghĩa rõ ràng | All artifacts | `project-rules.md` GLOBAL-PROJ-01/02 | Kiểm tra scope section | Scope cụ thể, measurable | MAJOR |
| CMN-11 | Scope | Out of Scope liệt kê với lý do (deferred, not needed, explicit decision) | Requirement, RD, BD | `requirement-rules.md` PHASE-REQ-03 | Kiểm tra Out of Scope section | Lý do cụ thể, không "Pending/TBD" | MAJOR |
| CMN-12 | Scope | Không có thay đổi ngoài phạm vi đã duyệt | All artifacts | `change-management-rules.md` | So sánh với approved baseline | Không scope creep | CRITICAL |

### 5. Terminology Consistency
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CMN-13 | Terminology | Thuật ngữ nghiệp vụ tuân thủ `glossary.md` | All artifacts | `documentation-rules.md`, `glossary.md` | Tra cứu glossary | Term nhất quán | MINOR |
| CMN-14 | Terminology | ID format tuân quy ước: `REQ-D{domain}-{nn}`, `UC-D{domain}-{nn}`, `BD-D{domain}-{nn}`, `DD-D{domain}-{nn}`, `TC-D{domain}-{nn}` | All artifacts | Phase rules | Regex check | ID format đúng | MAJOR |
| CMN-15 | Terminology | Không tự tạo thuật ngữ/viết tắt mới không có trong glossary | All artifacts | `documentation-rules.md` | Kiểm tra term mới | Term mới có trong glossary hoặc Q&A | MINOR |

### 6. Human Readability
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CMN-16 | Readability | Ngôn ngữ tự nhiên, cấu trúc logic, có heading/table/diagram | All artifacts | `documentation-rules.md` | Đọc artifact | Dễ hiểu bởi BA/Developer/QA | MINOR |
| CMN-17 | Readability | Có ví dụ synthetic data, wireframe text, Mermaid diagram khi cần | BD, DD, Test Case | `bd-rules.md`, `dd-rules.md` | Kiểm tra visual aids | Visual aids hỗ trợ hiểu nghiệp vụ | MINOR |
| CMN-18 | Readability | Status label rõ: Confirmed/Proposal/Pending/Q&A/N/A | BD, DD | `bd-rules.md` PHASE-BD-04 | Kiểm tra label | Label rõ ràng | MINOR |

### 7. Unconfirmed Information & Q&A
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CMN-19 | Q&A | Thông tin chưa xác nhận → tạo Q&A, dừng phần phụ thuộc | Requirement, RD, BD | `requirement-rules.md` PHASE-REQ-05 | Kiểm tra Q&A links | Q&A ID có trong artifact | MAJOR |
| CMN-20 | Q&A | Q&A blocking scope: Status phải Confirmed (Human Confirm evidence) | Requirement, RD, BD | `qa-template.md`, `quality-gates.md#qa` | Kiểm tra Q&A status | Blocking Q&A = Confirmed | CRITICAL |
| CMN-21 | Q&A | AI Recommendation ≠ Human Answer (phân biệt rõ) | Q&A artifact | `qa-template.md` | Kiểm tra field Recommendation vs Answer | Hai field riêng biệt | MAJOR |
| CMN-22 | Q&A | Decision Impact Table cập nhật cho mỗi Q&A Confirmed | Q&A artifact | `qa-template.md` | Kiểm tra Decision Impact Table | Table có entry cho Q&A Confirmed | MAJOR |

### 8. No Guessing / No Invented Business
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CMN-23 | No Guess | Không tự bổ sung/suy đoán business requirement, rule, policy, scope, algorithm | All artifacts | `requirement-rules.md` PHASE-REQ-05, `review-rules.md` | Kiểm tra logic không có source | Mọi logic có upstream source | CRITICAL |
| CMN-24 | No Guess | Không điền mặc định cho missing/ambiguous | All artifacts | `requirement-rules.md` PHASE-REQ-05 | Kiểm tra giá trị default | Không có default assumption | CRITICAL |
| CMN-25 | No Guess | Không tự quyết định kỹ thuật thay thế business decision | BD, DD | `bd-rules.md` PHASE-BD-15, `dd-rules.md` | Kiểm tra design decision | Decision trace về NFR/Q&A | MAJOR |

### 9. No Secrets / No Real Data
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CMN-26 | Security | Không hardcode password, token, API key, secret | All artifacts | `security-rules.md` | Grep patterns | Không secret | CRITICAL |
| CMN-27 | Security | Không dùng dữ liệu nhân sự thật (email, tên, CCCD, lương) | All artifacts | `security-rules.md`, `database-rules.md` | Scan PII patterns | Chỉ synthetic data | CRITICAL |
| CMN-28 | Security | Config nhạy cảm externalized (env, Secrets Manager) | Code, DD, Deployment | `security-rules.md` | Kiểm tra config | Không secret trong code/artifact | CRITICAL |

### 10. Traceability & Human Approval
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CMN-29 | Traceability | Traceability Matrix 11 cột cập nhật (Requirement→Q&A→RD/AC→BD→DD/API→Code/Migration→Test Case→Execution Result→Review/Approval Evidence→Coverage/Gap) | RD, BD, DD, Code, Test Case | `traceability-matrix-template.md`, `review-rules.md` PHASE-REVIEW-10 | Kiểm tra matrix | Matrix đầy đủ, bidirectional | MAJOR |
| CMN-30 | Traceability | Backward trace: Artifact ID → Upstream ID(s) | All artifacts | `review-rules.md` PHASE-REVIEW-10 | Kiểm tra backward links | Mọi item có upstream | MAJOR |
| CMN-31 | Traceability | Forward trace: Artifact ID → Downstream ID(s) (Pending nếu chưa tạo) | RD, BD, DD | `review-rules.md` PHASE-REVIEW-10 | Kiểm tra forward links | Downstream = Pending/ID | MINOR |
| CMN-32 | Approval | Human Approval Record 7 trường: Stage/Scope/Version, Approver, Timestamp, Decision, Review Link, Evidence, Accepted Minor | All gates | `prompt-approval-record.md`, `quality-gates.md#approval` | Kiểm tra approval record | 7 trường đầy đủ | CRITICAL |
| CMN-33 | Approval | AI Review PASS ≠ Human Approval (không tự ghi Approve) | All gates | `review-rules.md` PHASE-REVIEW-05 | Kiểm tra review record | AI Review + Human Approval riêng | CRITICAL |

---

## Scoring & Gate Decision

| Criteria | Result |
|---|---|
| All applicable CMN-XX PASS | **PASS** |
| Any FAIL | **FAIL** → Fix → Re-review |
| Any NEED_HUMAN | **NEED_HUMAN** → Block until Human answer |
| Minor remain | Allowed với impact documented |

**Note**: Common checklist KHÔNG độc lập gating. Kết quả PASS/FAIL/NEED_HUMAN của Common checklist đóng góp vào gate decision của checklist chuyên môn.

---

## Review Record

| Review ID | Gate | Target | Reviewer | Date | Result |
|---|---|---|---|---|---|
| REVIEW-CMN-{SCOPE}-{REV} | Common | {Artifact}-{version} | {Name} | {Date} | PASS/FAIL/NEED_HUMAN |

---

## Review & Human Approval Record (Checklist)

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-COMMON-REVIEW-CHECKLIST v1.0 / Draft 2026-12-07 | **PENDING** | - | - | - |