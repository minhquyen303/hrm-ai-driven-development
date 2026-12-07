# Requirement & Q&A Review Checklist — HRM

| Metadata | Giá trị |
|---|---|
| Document ID | REQUIREMENT-QA-REVIEW-CHECKLIST |
| Version | 1.0 |
| Status | **Approved for AI Review** |
| Related Documents | `ai/rules/phases/requirement-rules.md`, `ai/rules/phases/review-rules.md`, `ai/quality-gates.md#requirement`, `ai/quality-gates.md#qa`, `ai/templates/requirement-template.md`, `ai/templates/qa-template.md`, `ai/context/requirement-context.md`, `ai/checklists/common-review-checklist.md` |

---

## Mục đích

Checklist cho **Requirement Review Gate** (Requirement) và **Q&A Review Gate** (Q&A). Dùng cho `analyze-requirement` skill và review Requirement/Q&A artifacts.

Reviewer đánh giá từng item: **PASS / FAIL / NEED_HUMAN / N/A**.

**Lưu ý**: Checklist này thay thế file cũ `requirement-review-checklist.md` (v1.0) — tách riêng RD review sang `rd-review-checklist.md`.

---

## Phần A: Requirement Review (Requirement Gate)

### A1. Requirement Analysis Completeness
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| REQ-01 | Completeness | Input stakeholder need được phân tích đầy đủ | Requirement | `requirement-rules.md` PHASE-REQ-01 | Đối chiếu stakeholder input vs artifact | Mọi need có REQ-ID | MAJOR |
| REQ-02 | Completeness | Mọi yêu cầu có REQ-ID ổn định: `REQ-D{domain}-{nn}` | Requirement | `requirement-rules.md` PHASE-REQ-02 | Regex check ID format | ID format đúng, unique | MAJOR |
| REQ-03 | Completeness | Phân loại 5 loại: FR (Functional), NFR (Non-functional), BR (Business Rule), CON (Constraint), DR (Data Requirement) — không uncategorized | Requirement | `requirement-rules.md` PHASE-REQ-02 | Kiểm tra type field | Mọi REQ có type hợp lệ | MAJOR |
| REQ-04 | Completeness | Nguồn (source) và trạng thái (Confirmed/Proposed/Open) rõ ràng | Requirement | `requirement-rules.md` PHASE-REQ-02 | Kiểm tra source/status fields | Source + status đầy đủ | MAJOR |
| REQ-05 | Completeness | Business Objective, Scope, Actors được định nghĩa | Requirement | `requirement-template.md` | Kiểm tra sections | 3 sections đầy đủ | MAJOR |

### A2. Out of Scope Handling
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| REQ-06 | Scope | Out of Scope có lý do cụ thể: deferred to phase 2, not needed, explicit decision | Requirement | `requirement-rules.md` PHASE-REQ-03 | Kiểm tra Out of Scope section | Lý do cụ thể từng item | MAJOR |
| REQ-07 | Scope | Không để "Pending" hoặc "TBD" trong Out of Scope | Requirement | `requirement-rules.md` PHASE-REQ-03 | Grep "Pending\|TBD" | Không có Pending/TBD | MAJOR |
| REQ-08 | Scope | Future consideration documented (nếu deferred) | Requirement | `requirement-rules.md` PHASE-REQ-03 | Kiểm tra deferred items | Có note future consideration | MINOR |

### A3. 12-Point Detection Checklist (PHASE-REQ-04)
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| REQ-09 | Detection | Actor thiếu — mọi UC phải có actor rõ ràng | Requirement | `requirement-rules.md` PHASE-REQ-04 | Kiểm tra UC actors | Mọi UC có actor | MAJOR |
| REQ-10 | Detection | Trigger thiếu — sự kiện khởi động UC | Requirement | `requirement-rules.md` PHASE-REQ-04 | Kiểm tra UC trigger | Mọi UC có trigger | MAJOR |
| REQ-11 | Detection | Precondition thiếu — trạng thái trước khi UC chạy | Requirement | `requirement-rules.md` PHASE-REQ-04 | Kiểm tra UC precondition | Mọi UC có precondition | MAJOR |
| REQ-12 | Detection | Postcondition thiếu — trạng thái sau khi UC hoàn tất | Requirement | `requirement-rules.md` PHASE-REQ-04 | Kiểm tra UC postcondition | Mọi UC có postcondition | MAJOR |
| REQ-13 | Detection | Main flow thiếu — bước chính của UC | Requirement | `requirement-rules.md` PHASE-REQ-04 | Kiểm tra UC main flow | Mọi UC có main flow | MAJOR |
| REQ-14 | Detection | Exception flow thiếu — luồng ngoại lệ | Requirement | `requirement-rules.md` PHASE-REQ-04 | Kiểm tra UC exception flow | Mọi UC có exception flow | MAJOR |
| REQ-15 | Detection | Business Rule ngầm — rule không được khai báo tường minh | Requirement | `requirement-rules.md` PHASE-REQ-04 | Đọc requirement tìm rule ngầm | Không rule ngầm | CRITICAL |
| REQ-16 | Detection | Data requirement thiếu — entity/attribute chưa nêu | Requirement | `requirement-rules.md` PHASE-REQ-04 | Kiểm tra data requirements | Data req đầy đủ | MAJOR |
| REQ-17 | Detection | Authorization thiếu — quyền truy cập, data scope | Requirement | `requirement-rules.md` PHASE-REQ-04 | Kiểm tra authZ requirements | AuthZ req đầy đủ | CRITICAL |
| REQ-18 | Detection | NFR không đo được — qualitative only ("hệ thống phải nhanh") | Requirement | `requirement-rules.md` PHASE-REQ-04 | Kiểm tra NFR measurable | NFR có metric/target | MAJOR |
| REQ-19 | Detection | Out of Scope ngầm — chức năng ngầm hiểu nhưng không khai báo | Requirement | `requirement-rules.md` PHASE-REQ-04 | Đọc requirement tìm implicit scope | Không implicit scope | MAJOR |
| REQ-20 | Detection | Mâu thuẫn nội bộ/upstream — requirement xung đột nhau | Requirement | `requirement-rules.md` PHASE-REQ-04 | Cross-check requirements | Không mâu thuẫn | CRITICAL |

### A4. Q&A Structure & Process
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| REQ-21 | Q&A Structure | Q&A ID format: `QA-D{domain}-{nn}` | Q&A | `qa-template.md`, `requirement-rules.md` PHASE-REQ-06 | Regex check | ID format đúng | MAJOR |
| REQ-22 | Q&A Structure | 11 fields đầy đủ: Affected ID, Question, Reason, Options (≥2 + trade-off), Recommendation, Impact, Answerer Role, Answer, Evidence/Date, Status, Blocked Scope | Q&A | `qa-template.md`, `requirement-rules.md` PHASE-REQ-07 | Kiểm tra từng Q&A record | 11 fields present | MAJOR |
| REQ-23 | Q&A Process | Status rules: Open → Answered → **Confirmed (Human Confirm evidence)** — AI Recommendation ≠ Human Answer | Q&A | `qa-template.md`, `quality-gates.md#qa` | Kiểm tra status transition | Human Confirm evidence cho Confirmed | CRITICAL |
| REQ-24 | Q&A Process | Decision Impact Table cập nhật cho mỗi Q&A Confirmed | Q&A | `qa-template.md` | Kiểm tra Decision Impact Table | Table có entry cho Q&A Confirmed | MAJOR |
| REQ-25 | Q&A Process | Options ≥ 2 với trade-off rõ ràng (pros/cons) | Q&A | `qa-template.md` | Kiểm tra Options field | ≥2 options, có trade-off | MAJOR |

### A5. No Guessing Principle
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| REQ-26 | No Guess | Không tự bổ sung/suy đoán business requirement, rule, policy, scope, algorithm | Requirement, Q&A | `requirement-rules.md` PHASE-REQ-05 | Kiểm tra logic không có source | Mọi logic có upstream source | CRITICAL |
| REQ-27 | No Guess | Thiếu thông tin → tạo Q&A, dừng phần phụ thuộc | Requirement, Q&A | `requirement-rules.md` PHASE-REQ-05 | Kiểm tra Q&A links cho missing info | Q&A ID có cho missing info | MAJOR |
| REQ-28 | No Guess | Không điền mặc định cho missing/ambiguous | Requirement, Q&A | `requirement-rules.md` PHASE-REQ-05 | Kiểm tra giá trị default | Không có default assumption | CRITICAL |

---

## Phần B: Q&A Review (Q&A Gate)

### B1. Q&A Quality & Completeness
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| QA-01 | Quality | Question cụ thể, có ngữ cảnh, không vague | Q&A | `qa-template.md` | Đọc Question field | Question clear, specific | MAJOR |
| QA-02 | Quality | Reason giải thích tại sao cần Q&A (ambiguity, conflict, missing info) | Q&A | `qa-template.md` | Đọc Reason field | Reason cụ thể | MAJOR |
| QA-03 | Quality | Options bao phủ khả năng, trade-off business/technical rõ | Q&A | `qa-template.md` | Đọc Options field | Options exhaustive, trade-off clear | MAJOR |
| QA-04 | Quality | AI Recommendation có justification, không ép buộc Human | Q&A | `qa-template.md` | Đọc Recommendation field | Recommendation có lý do | MINOR |
| QA-05 | Quality | Impact phân tích: Requirement, RD, BD, DD, Code, Test, Deployment | Q&A | `qa-template.md` | Đọc Impact field | Impact đầy đủ 7 chiều | MAJOR |
| QA-06 | Quality | Answerer Role đúng vai trò (BA, PO, Architect, Security, Infra) | Q&A | `qa-template.md` | Kiểm tra Answerer Role | Role phù hợp question | MINOR |
| QA-07 | Quality | Answer có Evidence/Date, không chỉ ý kiến | Q&A | `qa-template.md` | Kiểm tra Evidence/Date | Evidence cụ thể (doc, meeting, policy) | MAJOR |
| QA-08 | Quality | Blocked Scope xác định đúng artifact/gate bị chặn | Q&A | `qa-template.md` | Kiểm tra Blocked Scope | Scope cụ thể (RD gate, BD gate, etc.) | MAJOR |

### B2. Q&A Resolution & Gate Impact
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| QA-09 | Resolution | Q&A blocking Requirement/RD scope: Status = Confirmed | Q&A | `quality-gates.md#qa` | Kiểm tra status | Confirmed với Human evidence | CRITICAL |
| QA-10 | Resolution | Q&A Answer không mâu thuẫn với approved upstream | Q&A | `review-rules.md` PHASE-REVIEW-11 | Cross-check Answer vs upstream | Không mâu thuẫn | CRITICAL |
| QA-11 | Resolution | Decision Impact Table: Affected artifacts, Action needed, Re-review scope | Q&A | `qa-template.md` | Kiểm tra Decision Impact Table | Table actionable | MAJOR |

---

## Scoring & Gate Decision

### Requirement Gate
| Criteria | Result |
|---|---|
| All REQ-01 to REQ-28 PASS | **PASS** → Proceed to Q&A/RD |
| Any FAIL | **FAIL** → Fix → Re-review |
| Any NEED_HUMAN | **NEED_HUMAN** → Block until Human answer |

### Q&A Gate
| Criteria | Result |
|---|---|
| All QA-01 to QA-11 PASS | **PASS** → Proceed to RD |
| Any FAIL | **FAIL** → Fix Q&A → Re-review |
| Any NEED_HUMAN | **NEED_HUMAN** → Block until Human answer |

**Minor remain**: Allowed với impact documented (presentation/wording, không đổi meaning/block stage).

---

## Review Record

| Review ID | Gate | Target | Reviewer | Date | Result |
|---|---|---|---|---|---|
| REVIEW-REQ-{SCOPE}-{REV} | Requirement | Requirement-{domain}-v{version} | {Name} | {Date} | PASS/FAIL/NEED_HUMAN |
| REVIEW-QA-{SCOPE}-{REV} | Q&A | QA-{domain}-v{version} | {Name} | {Date} | PASS/FAIL/NEED_HUMAN |

---

## Review & Human Approval Record (Checklist)

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-REQUIREMENT-QA-REVIEW-CHECKLIST v1.0 / Draft 2026-12-07 | **PENDING** | - | - | - |