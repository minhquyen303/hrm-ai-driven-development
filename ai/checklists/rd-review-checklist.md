# RD Review Checklist — HRM

| Metadata | Giá trị |
|---|---|
| Document ID | RD-REVIEW-CHECKLIST |
| Version | 1.0 |
| Status | **Approved for AI Review** |
| Related Documents | `ai/rules/phases/requirement-rules.md`, `ai/rules/phases/rd-rules.md`, `ai/rules/phases/review-rules.md`, `ai/quality-gates.md#rd`, `ai/templates/rd-template.md`, `ai/templates/qa-template.md`, `ai/context/requirement-context.md`, `ai/checklists/common-review-checklist.md` |

---

## Mục đích

Checklist cho **RD Review Gate**. Dùng cho `create-rd` và `review-rd` skills. Được tách riêng từ Requirement/Q&A checklist.

Reviewer đánh giá từng item: **PASS / FAIL / NEED_HUMAN / N/A**.

---

## 14 Review Criteria

### B1. Upstream Approval Prerequisite (PHASE-RD-01)
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| RD-01 | Prerequisite | Requirement đã Human Approve (không phải Draft) | RD | `rd-rules.md` PHASE-RD-01, `quality-gates.md#rd` | Kiểm tra Requirement status | Requirement = Approved — Baseline | CRITICAL |
| RD-02 | Prerequisite | Q&A blocking RD scope đều Confirmed (Open/Answered block scope) | RD | `rd-rules.md` PHASE-RD-01, `quality-gates.md#qa` | Kiểm tra Q&A status | Blocking Q&A = Confirmed | CRITICAL |

### B2. Use Case Structure (PHASE-RD-02, 03)
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| RD-03 | UC Structure | UC ID format: `UC-D{domain}-{nn}`, map 1:1 với REQ-ID | RD | `rd-rules.md` PHASE-RD-02 | Regex check + mapping check | UC ID format, 1:1 mapping | MAJOR |
| RD-04 | UC Structure | Main Flow: numbered steps, action + expected outcome, không跳步 (bỏ bước) | RD | `rd-rules.md` PHASE-RD-03 | Đọc Main Flow | Steps numbered, complete, action+outcome | MAJOR |
| RD-05 | UC Structure | Exception Flow: A1, A2... format tách riêng từ Main Flow | RD | `rd-rules.md` PHASE-RD-03 | Kiểm tra Exception Flow format | A1, A2... format, separate section | MAJOR |
| RD-06 | UC Structure | Precondition, Postcondition, Trigger, Actor đầy đủ mỗi UC | RD | `rd-rules.md` PHASE-RD-02, 03 | Kiểm tra 4 fields mỗi UC | 4 fields present | MAJOR |

### B3. Business Rules in RD (PHASE-RD-04)
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| RD-07 | BR | Liệt kê tất cả BR áp dụng cho UC | RD | `rd-rules.md` PHASE-RD-04 | Cross-check UC vs BR table | Mọi UC có BR liên quan | MAJOR |
| RD-08 | BR | Format: `BR-D{domain}-{nn}: [logic]` | RD | `rd-rules.md` PHASE-RD-04 | Regex check BR-ID + logic | Format đúng | MAJOR |
| RD-09 | BR | Link nguồn: `REQ-D{domain}-{nn} / QA-D{domain}-{nn}` | RD | `rd-rules.md` PHASE-RD-04 | Kiểm tra source field | Source traceable | MAJOR |
| RD-10 | BR | BR không duplicate FR — BR là logic/ràng buộc, FR là "hệ thống làm gì" | RD | `rd-rules.md` PHASE-RD-04 | So sánh BR vs FR | Không duplicate | MAJOR |

### B4. Acceptance Criteria (PHASE-RD-05)
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| RD-11 | AC | Format Given/When/Then (ưu tiên) hoặc Measurable Criteria | RD | `rd-rules.md` PHASE-RD-05 | Kiểm tra AC format | GWT hoặc measurable | MAJOR |
| RD-12 | AC | AC-ID duy nhất: `AC-D{domain}-{nn}` | RD | `rd-rules.md` PHASE-RD-05 | Regex check AC-ID | ID format đúng, unique | MAJOR |
| RD-13 | AC | Coverage 5 loại: Happy path, Validation/Boundary, Exception, Authorization, State transition | RD | `rd-rules.md` PHASE-RD-05 | Kiểm tra AC coverage matrix | 5 loại covered per UC | CRITICAL |
| RD-14 | AC | Trace ngược: RD ID + REQ/QA nguồn | RD | `rd-rules.md` PHASE-RD-05, `traceability-matrix-template.md` | Kiểm tra traceability matrix | Backward trace complete | MAJOR |

### B5. NFR Measurable (PHASE-RD-06)
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| RD-15 | NFR | NFR-ID, Yêu cầu, Cách đo/mục tiêu (ví dụ: "Login < 500ms p95"), Nguồn | RD | `rd-rules.md` PHASE-RD-06 | Kiểm tra NFR table | 4 fields đầy đủ | MAJOR |
| RD-16 | NFR | Không NFR qualitative only ("hệ thống phải nhanh", "an toàn") | RD | `rd-rules.md` PHASE-RD-06 | Kiểm tra NFR measurable | Mọi NFR có metric/target | MAJOR |

### B6. Data Requirements — Logical Level (PHASE-RD-07)
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| RD-17 | Data | Entity, Attribute, Type (logical: UUID, String, DateTime, Enum, Boolean) | RD | `rd-rules.md` PHASE-RD-07 | Kiểm tra Data Requirements table | Logical types, không physical | MAJOR |
| RD-18 | Data | Constraints: PK, FK, UNIQUE, NOT NULL, CHECK, Enum values | RD | `rd-rules.md` PHASE-RD-07 | Kiểm tra constraints | Constraints khai báo logical | MAJOR |
| RD-19 | Data | Ownership: Owned / Cross-ref Read-only | RD | `rd-rules.md` PHASE-RD-07 | Kiểm tra ownership column | Ownership rõ ràng | MAJOR |
| RD-20 | Data | **Không** column length, index, partition, physical type | RD | `rd-rules.md` PHASE-RD-07 | Scan physical terms | Không physical detail | MAJOR |

### B7. Authorization Requirements (PHASE-RD-08)
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| RD-21 | AuthZ | Tham chiếu Permission Matrix (`PERM-D{domain}-{shortname}`) | RD | `rd-rules.md` PHASE-RD-08 | Kiểm tra Permission Matrix ref | Matrix ID present | MAJOR |
| RD-22 | AuthZ | Data Scope: Admin=All, Manager=Managed, Employee=Self | RD | `rd-rules.md` PHASE-RD-08, `security-rules.md` | Kiểm tra Data Scope rules | 3-level scope defined | CRITICAL |
| RD-23 | AuthZ | Enforcement: Backend Service layer | RD | `rd-rules.md` PHASE-RD-08 | Kiểm tra enforcement point | Service layer enforcement | MAJOR |
| RD-24 | AuthZ | Default Deny | RD | `rd-rules.md` PHASE-RD-08, `security-rules.md` | Kiểm tra default policy | Default Deny stated | CRITICAL |
| RD-25 | AuthZ | Resource, Action, Role, Scope per UC rõ ràng | RD | `rd-rules.md` PHASE-RD-08 | Kiểm tra UC authZ table | 4 fields per UC | MAJOR |

### B8. Traceability Matrix — 11 Columns (PHASE-RD-09)
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| RD-26 | Traceability | Columns: Requirement, Q&A, RD/AC, BD, DD/API, Code/Migration, Test Case, Execution Result, Review/Approval Evidence, Coverage/Gap | RD | `traceability-matrix-template.md`, `review-rules.md` PHASE-REVIEW-10 | Kiểm tra matrix columns | 11 columns present | MAJOR |
| RD-27 | Traceability | Backward: RD ID → REQ ID + Q&A ID | RD | `review-rules.md` PHASE-REVIEW-10 | Kiểm tra backward links | Mọi RD item có upstream | MAJOR |
| RD-28 | Traceability | Forward: RD ID → AC ID, NFR ID, BD ID (Pending), DD ID (Pending) | RD | `review-rules.md` PHASE-REVIEW-10 | Kiểm tra forward links | Forward = Pending/ID | MINOR |
| RD-29 | Traceability | Cross-ref: Q&A ID → affected RD/BD/DD | RD | `review-rules.md` PHASE-REVIEW-10 | Kiểm tra Q&A cross-ref | Q&A linked to affected | MAJOR |

### B9. No Design Detail (PHASE-RD-10)
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| RD-30 | Boundary | Không class/method, API schema, SQL/DDL, physical DB design | RD | `rd-rules.md` PHASE-RD-10 | Scan design terms | Không design detail | MAJOR |
| RD-31 | Boundary | Không validation regex, error code mapping, transaction isolation | RD | `rd-rules.md` PHASE-RD-10 | Scan technical terms | Không technical detail | MAJOR |
| RD-32 | Boundary | Không concurrency control, sequence diagram, frontend component | RD | `rd-rules.md` PHASE-RD-10 | Scan technical terms | Không technical detail | MAJOR |
| RD-33 | Boundary | Không security config detail (CORS, CSP) | RD | `rd-rules.md` PHASE-RD-10 | Scan security config | Không security config | MAJOR |

### B10. Sufficient for BD (PHASE-RD-11)
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| RD-34 | Sufficiency | RD cung cấp đủ info cho BD thiết kế: flow, BR, data relationship, authZ intent, NFR target, exception handling | RD | `rd-rules.md` PHASE-RD-11 | Đánh giá BD-readiness | BD có thể thiết kế không cần Q&A thêm | MAJOR |
| RD-35 | Sufficiency | Nếu thiếu → Q&A → block BD | RD | `rd-rules.md` PHASE-RD-11 | Kiểm tra missing info có Q&A | Missing info = Q&A created | MAJOR |

### B11. State Definitions (PHASE-RD-12)
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| RD-36 | State | Mọi entity state: possible values, transition rules, trigger, authZ per transition | RD | `rd-rules.md` PHASE-RD-12 | Kiểm tra State Definitions table | 4 fields per state | MAJOR |
| RD-37 | State | State machine diagram (Mermaid) khuyến nghị | RD | `rd-rules.md` PHASE-RD-12 | Kiểm tra Mermaid diagram | Diagram present (recommended) | MINOR |

### B12. Error Scenarios per UC (PHASE-RD-13)
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| RD-38 | Error | Condition, HTTP status, error code (RFC 7807 type), user message, system behavior | RD | `rd-rules.md` PHASE-RD-13 | Kiểm tra Error Scenarios table | 5 fields per error | MAJOR |
| RD-39 | Error | Align với DD error handling design (khi DD có) | RD | `rd-rules.md` PHASE-RD-13 | Cross-check RD vs DD (nếu có) | Consistent error codes | MAJOR |

### B13. Cross-Domain Dependencies (PHASE-RD-14)
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| RD-40 | Cross-Domain | Dependency, interface needed, Q&A ID nếu chưa rõ, blocked scope | RD | `rd-rules.md` PHASE-RD-14 | Kiểm tra Cross-Domain Dependencies table | 4 fields per dependency | MAJOR |

### B14. Self-Check Completeness (PHASE-RD-15)
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| RD-41 | Self-Check | Upstream approved | RD | `rd-rules.md` PHASE-RD-15 | Kiểm tra frontmatter/status | Upstream approved | CRITICAL |
| RD-42 | Self-Check | UC ID format | RD | `rd-rules.md` PHASE-RD-15 | Kiểm tra UC IDs | Format đúng | MAJOR |
| RD-43 | Self-Check | 11 sections per UC (Actor, Trigger, Precondition, Postcondition, Main Flow, Exception Flow, BR, AC, NFR, Data, AuthZ) | RD | `rd-rules.md` PHASE-RD-15 | Kiểm tra UC structure | 11 sections complete | MAJOR |
| RD-44 | Self-Check | BR separate FR, BR-ID, source | RD | `rd-rules.md` PHASE-RD-15 | Kiểm tra BR table | BR distinct từ FR | MAJOR |
| RD-45 | Self-Check | AC Given/When/Then, coverage 5 types | RD | `rd-rules.md` PHASE-RD-15 | Kiểm tra AC | GWT + 5 types | CRITICAL |
| RD-46 | Self-Check | NFR measurable | RD | `rd-rules.md` PHASE-RD-15 | Kiểm tra NFR | Measurable targets | MAJOR |
| RD-47 | Self-Check | Data req logical, ownership | RD | `rd-rules.md` PHASE-RD-15 | Kiểm tra Data Req | Logical + ownership | MAJOR |
| RD-48 | Self-Check | AuthZ ref Permission Matrix, scope | RD | `rd-rules.md` PHASE-RD-15 | Kiểm tra AuthZ | Matrix + scope | CRITICAL |
| RD-49 | Self-Check | Traceability matrix 11 cols, bidirectional | RD | `rd-rules.md` PHASE-RD-15 | Kiểm tra matrix | 11 cols + bidirectional | MAJOR |
| RD-50 | Self-Check | No design detail | RD | `rd-rules.md` PHASE-RD-15 | Scan design terms | Không design detail | MAJOR |
| RD-51 | Self-Check | State def complete | RD | `rd-rules.md` PHASE-RD-15 | Kiểm tra State Def | 4 fields per state | MAJOR |
| RD-52 | Self-Check | Error scenarios | RD | `rd-rules.md` PHASE-RD-15 | Kiểm tra Error Scenarios | 5 fields per error | MAJOR |
| RD-53 | Self-Check | Cross-domain deps | RD | `rd-rules.md` PHASE-RD-15 | Kiểm tra Cross-Domain | Dependencies table | MAJOR |
| RD-54 | Self-Check | Metadata complete (Document ID, Version, Status, Related Documents) | RD | `documentation-rules.md` | Kiểm tra frontmatter | Frontmatter đầy đủ | MAJOR |

---

## Scoring & Gate Decision

| Criteria | Result |
|---|---|
| All RD-01 to RD-54 PASS | **PASS** → Proceed to BD |
| Any FAIL | **FAIL** → Fix revision → Re-review |
| Any NEED_HUMAN | **NEED_HUMAN** → Block until Human answer |

**Minor remain**: Allowed với impact documented (presentation/wording, không đổi meaning/block stage).

---

## Review Record

| Review ID | Gate | Target | Reviewer | Date | Result |
|---|---|---|---|---|---|
| REVIEW-RD-{SCOPE}-{REV} | RD | RD-{domain}-v{version} | {Name} | {Date} | PASS/FAIL/NEED_HUMAN |

---

## Review & Human Approval Record (Checklist)

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-RD-REVIEW-CHECKLIST v1.0 / Draft 2026-12-07 | **PENDING** | - | - | - |