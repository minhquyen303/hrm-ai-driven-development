# BD Rules — HRM

| Metadata | Giá trị |
|---|---|
| Document ID | PHASE-BD |
| Version | 1.1 |
| Status | **Approved — In AI Review** |
| Related Documents | `ai/rules/README.md`, `ai/rules/phases/rd-rules.md`, `ai/rules/phases/dd-rules.md`, `ai/context/design-principles.md`, `ai/context/architecture.md`, `ai/context/business-context.md`, `ai/templates/bd-template.md`, `ai/checklists/bd-review-checklist.md`, `ai/quality-gates.md#bd`, `ai/rules/global/architecture-rules.md` |

---

## Mục đích

Định nghĩa quy tắc cho **Basic Design (BD)** — thiết kế tổng quan function-driven, business-first: function organization, screen design, processing flow, business rules, logical data, API overview, authorization, NFR mapping, traceability.

---

## Rules

| Rule ID | Rule | Level | Reason | Verification Method |
|---|---|---|---|---|
| PHASE-BD-01 | **BD dựa trên RD đã Human Approve**: Không tạo BD từ RD chưa PASS + Human Approve. RD version chính xác phải ghi trong BD frontmatter. | MUST | SDLC gate; quality-gates.md#bd | BD frontmatter: upstream RD ID, version, approval evidence |
| PHASE-BD-02 | **Function-Driven Organization**: BD tổ chức theo **Function** (chức năng nghiệp vụ), mỗi function có **Function ID** ổn định: `BD-D{domain}-FN-{nn}` (ví dụ: BD-D01-FN-01). Mỗi function trace ngược RD ID/UC ID/AC ID. Không tổ chức theo layer/tech. | MUST | Design-principles.md; basic-design-rules.md (old) §1 | BD structure: function sections with BD-FN-ID; traceability table |
| PHASE-BD-03 | **Function Required Fields** (bắt buộc per function): Purpose (mục đích nghiệp vụ), Actor, Preconditions, Screen (khi áp dụng: wireframe text, screen items, events), Inputs/Outputs, Processing Flow (main + exception + alternative), Business Rules, Exception Handling, Data Processing (logical entity, CRUD), Authorization Intent (role, scope, condition), Postconditions. N/A phải có lý do. | MUST | Basic-design-rules.md (old) §2; design-principles.md | Each function section has all 11 fields |
| PHASE-BD-04 | **Business-First Writing**: Viết cho khách hàng/BrSE/SE/Dev/Tester. Ngôn ngữ tự nhiên +术语 từ glossary.md. Ưu tiên bảng, ví dụ synthetic data, wireframe text, Mermaid diagram. Đánh dấu: Confirmed/Proposal/Pending/Q&A/N/A. Trace về RD/Requirement ID đã duyệt. | MUST | Design-principles.md §1; basic-design-rules.md (old) §3 | Content: business language first; tables/diagrams; status labels |
| PHASE-BD-05 | **Screen Design** (khi có UI): Wireframe text/layout, Screen Item table (item ID, label, type, validation, required, event), Screen Event table (event ID, trigger, action, next screen/state), Screen Transition diagram (Mermaid). Phân biệt: Confirmed vs Proposed. | MUST | Basic-design-rules.md (old) §2; bd-template.md | Screen section: wireframe, item table, event table, transition |
| PHASE-BD-06 | **Processing Flow**: Main flow (numbered steps), Alternative flow (A1, A2...), Exception flow (E1, E2...). Mỗi step: description, business rule ref (BR-ID), data access (entity, CRUD), authorization check, error handling. Sơ đồ Mermaid cho flow phức tạp. | MUST | Basic-design-rules.md (old) §2; implementability | Flow: numbered main, A1/A2 alt, E1/E2 exception; BR ref |
| PHASE-BD-07 | **Business Rules & Validation**: Liệt kê BR áp dụng (BR-ID từ RD + BR mới phát hiện tại BD). Validation rule: field, condition, error message, error code. Permission check: resource, action, role, data scope condition. Exception outcome: condition, HTTP status, error code, user message, system behavior. | MUST | Basic-design-rules.md (old) §2; traceability to RD | BR table: BR-ID, validation, permission, exception outcome |
| PHASE-BD-08 | **Logical Data Design**: Entity-Relationship diagram (Mermaid), Logical Entity table (entity, attribute, type, PK/FK/UK, ownership), Cross-domain reference (read-only, interface needed). **Không** physical schema (column length, index, partition) — việc DD. | MUST | Design-principles.md §2; basic-design-rules.md (old) §5 | ER diagram; logical entity table; ownership column |
| PHASE-BD-09 | **API Overview — Design-Time Interface Contract**: Endpoint list (method, path, summary, function ID ref), Request/Response structure (logical fields, not full JSON), AuthZ intent (role, scope), Error responses (HTTP status, error code). **Đây là design-time interface contract** — DD implement và refine thành OpenAPI full, **KHÔNG thay đổi business meaning** (endpoint, logical fields, authZ intent). **Không** full OpenAPI contract — việc DD. | MUST | Basic-design-rules.md (old) §2; design boundary; FIND-RULES-003 resolution | API table: logical fields only; authZ intent per endpoint; marked as design-time contract |
| PHASE-BD-10 | **Authorization Design**: Permission Matrix mapping (resource×action×role per function), Data Scope rules per function (Admin/Manager/Employee), Enforcement point (backend service), Default Deny. Cross-domain scope interface (e.g., D01 calls D02 for Manager scope) — định nghĩa interface contract. | MUST | Security-rules.md; architecture-rules.md GLOBAL-ARCH-04 | AuthZ section: matrix mapping, scope rules, interface contract |
| PHASE-BD-11 | **NFR Mapping**: Mỗi NFR từ RD map đến design decision: caching, indexing, async processing, pagination, rate limiting, encryption, retention, availability. Design decision trace về NFR-ID. | MUST | Design-principles.md; quality-gates.md#bd | NFR mapping table: NFR-ID → design decision |
| PHASE-BD-12 | **Cross-Section Consistency**: Function ↔ Screen ↔ Flow ↔ Data ↔ API ↔ AuthZ ↔ NFR phải nhất quán. Ví dụ: screen item ↔ API field ↔ data attribute. Business rule ↔ validation ↔ exception outcome. | MUST | Basic-design-rules.md (old) §5; quality | Consistency check: cross-reference table all aligned |
| PHASE-BD-13 | **Traceability**: Mỗi function, rule, screen item, logical entity, API endpoint, authZ rule trace về RD/AC/NFR ID. Downstream (DD/Code/Test) chưa tạo ghi Pending/Not created. Không tạo liên kết giả. | MUST | Sdlc-rules.md §3; traceability-matrix-template.md | Traceability matrix: all upstream links; downstream = Pending |
| PHASE-BD-14 | **Design Boundary — Không làm trong BD**: Class/method design, annotation, full physical schema, API contract hoàn chỉnh (request/response JSON schema), algorithm implement, validation logic chi tiết (regex, custom validator), error code mapping đầy đủ, transaction boundary, isolation level, concurrency control, sequence diagram chi tiết (object lifecycle), security config chi tiết (CORS origins, CSP directives). | MUST | Design-principles.md §2; basic-design-rules.md (old) §4 | BD content scan: no forbidden DD-level detail |
| PHASE-BD-15 | **BD Self-Check & Review Gate**: Creator self-check (all 14 rules above) → Independent Reviewer review per `ai/checklists/bd-review-checklist.md` (17 categories: Requirement Coverage, Business Accuracy, Business Completeness, Human Readability, Screen Design, Processing Flow, Business Rules, Exception Handling, Data Design, API Design, Authorization, Cross-section Consistency, Traceability, DD Readiness, Design Boundary, **MVP Scope**, **Open Q&A**). **MVP Scope Pass Criteria**: No feature outside approved MVP scope (GLOBAL-PROJ-01, GLOBAL-PROJ-02). **Open Q&A Pass Criteria**: All Q&A blocking BD scope are Confirmed; no Open/Answered Q&A in blocked scope. FAIL → fix revision riêng → re-review. **Chỉ PASS + Human Approve exact revision cho phép DD**. AI PASS ≠ Human Approval. | MUST | Quality-gates.md#bd; basic-design-rules.md (old) §7, §8; FIND-RULES-013 resolution | Self-check signed; review report PASS; Human Approval record; MVP Scope & Open Q&A criteria verified |

---

## Exceptions

| Exception ID | Rule ID | Lý do | Phạm vi | Thời hạn | Approver / Ngày | Status |
|---|---|---|---|---|---|---|
| (none) | — | — | — | — | — | — |

---

## Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-PHASE-BD v1.0 / Draft 2026-12-06 | **APPROVE RULES FOR REVIEW** | minhquyen3031994 | 2026-12-06 14:30 UTC+7 | Approved for AI Review with 15 other rule files |
| REVIEW-PHASE-BD v1.1 / Fix FIND-RULES-003, 013 | **FIX APPLIED** | AI Reviewer | 2026-12-06 16:15 UTC+7 | PHASE-BD-09: strengthened as design-time contract; PHASE-BD-15: added MVP Scope & Open Q&A pass criteria |

> **Versioning per** `change-management-rules.md` GLOBAL-CM-10: Version chỉ tăng khi có Human Approve. AI Review PASS ≠ version bump.