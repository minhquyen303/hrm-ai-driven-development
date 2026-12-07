# RD Rules — HRM

| Metadata | Giá trị |
|---|---|
| Document ID | PHASE-RD |
| Version | 1.0 |
| Status | **Approved — In AI Review** |
| Related Documents | `ai/rules/README.md`, `ai/rules/phases/requirement-rules.md`, `ai/rules/phases/bd-rules.md`, `ai/context/requirement-context.md`, `ai/templates/rd-template.md`, `ai/checklists/requirement-review-checklist.md`, `ai/quality-gates.md#rd` |

---

## Mục đích

Định nghĩa quy tắc chi tiết cho **Requirement Definition (RD)** artifact: use case detail, business rule, acceptance criteria, NFR, data requirements, authorization, traceability — tách biệt từ Requirement/Q&A rules để focus vào RD quality gate.

---

## Rules

| Rule ID | Rule | Level | Reason | Verification Method |
|---|---|---|---|---|
| PHASE-RD-01 | **RD dựa trên Requirement + Q&A đã Approve**: Không tạo RD từ Requirement chưa review/approve. Q&A Open/Answered (chưa Confirmed) block RD scope liên quan. | MUST | SDLC gate; quality-gates.md#rd | RD frontmatter: upstream approval evidence present |
| PHASE-RD-02 | **Use Case ID format**: `UC-D{domain}-{nn}` (ví dụ: UC-D01-01). Mỗi UC map 1:1 với RD ID (`RD-D{domain}-{shortname}`). RD có thể chứa multiple UC. | MUST | Traceability; requirement-context.md §3 | UC ID pattern match; UC→RD mapping table |
| PHASE-RD-03 | **Main Flow**: Các bước có thứ tự, rõ ràng, số thứ tự (1., 2., 3...). Mỗi bước: action + expected outcome. Không跳步. Exception flow tách riêng (A1, A2...). | MUST | Requirement-rules.md (old) §3; implementability | Main flow: numbered steps; exception flow: A1, A2 format |
| PHASE-RD-04 | **Business Rules (BR) trong RD**: Liệt kê tất cả BR áp dụng cho UC. Format: `BR-D{domain}-{nn}: [logic]`. Link nguồn: `REQ-D{domain}-{nn} / QA-D{domain}-{nn}`. BR **không duplicate** FR — BR là logic/ràng buộc, FR là "hệ thống làm gì". | MUST | Requirement-rules.md (old) §5.2; separation of concerns | BR table in RD: BR-ID, logic, source; no FR duplication |
| PHASE-RD-05 | **Acceptance Criteria (AC) — Given/When/Then**: Mỗi AC: `AC-D{domain}-{nn}: Given [precondition] When [action] Then [expected result]`. Coverage bắt buộc: Happy path, Validation/Boundary, Exception, Authorization, State transition. Mỗi AC trace ngược RD ID + REQ/QA nguồn. | MUST | Requirement-rules.md (old) §5.3; testability | AC format compliance; coverage matrix per UC |
| PHASE-RD-06 | **NFR Measurable**: Mỗi NFR: `NFR-D{domain}-{nn}: [requirement] — Target: [measurable criterion] — Source: [REQ/QA]`. Ví dụ: `NFR-D01-01: JWT TTL 30min — Target: exp claim = iat + 1800s — Source: QA-D01-02`. Không NFR qualitative only. | MUST | Requirement-rules.md (old) §5.4; verifiability | NFR table: measurable target column non-empty |
| PHASE-RD-07 | **Data Requirements — Logical Level**: Entity, Attribute, Type (logical: UUID, String, DateTime, Enum, Boolean), Constraints (PK, FK, UNIQUE, NOT NULL, CHECK, Enum values), Ownership (Owned/Cross-ref Read-only). **Không** column length, index, partition, physical type — việc DD. | MUST | Requirement-rules.md (old) §5.5; design boundary | Data req table: logical types only; ownership column |
| PHASE-RD-08 | **Authorization Requirements**: Tham chiếu Permission Matrix (`PERM-D{domain}-{shortname}`). Data Scope: Admin=All, Manager=Managed, Employee=Self. Enforcement: Backend Service layer. Default Deny. Ghi rõ: Resource, Action, Role, Scope per UC. | MUST | Requirement-rules.md (old) §5.6; security-rules.md | AuthZ section: Permission Matrix ref; scope per role |
| PHASE-RD-09 | **Traceability Matrix — 11 Columns**: Requirement, Q&A, RD/AC, BD, DD/API, Code/Migration, Test Case, Execution Result, Review/Approval Evidence, Coverage/Gap. Backward: mỗi RD ID → REQ ID + Q&A ID. Forward: RD ID → AC ID, NFR ID, BD ID (Pending), DD ID (Pending). Cross-ref: Q&A ID → affected RD/BD/DD. | MUST | Requirement-rules.md (old) §5.7, §7; review-rules.md PHASE-REVIEW-10; documentation-rules.md GLOBAL-DOC-06 | Matrix complete; bidirectional check passes |
| PHASE-RD-10 | **No Design Detail in RD**: Không class/method, API schema (request/response JSON), SQL/DDL, physical DB design, validation regex, error code mapping, transaction isolation, concurrency control, sequence diagram, frontend component, security config detail. Đây là ranh giới RD/BD/DD. | MUST | Requirement-context.md §3; design-principles.md | RD content scan: no forbidden design elements |
| PHASE-RD-11 | **Sufficient for BD**: RD phải cung cấp đủ thông tin để BD thiết kế: use case flow, business rule, data relationship, authorization intent, NFR target, exception handling. Nếu thiếu → Q&A → block BD. | MUST | Quality-gates.md#rd exit criteria | BD readiness check: all BD input available |
| PHASE-RD-12 | **State Definitions**: Mọi entity state (Account status, LeaveRequest status, WorkflowInstance status) phải định nghĩa rõ: possible values, transition rules, trigger, authorization per transition. State machine diagram (Mermaid) khuyến nghị. | MUST | Implementability; BD/DD input | State table: values, transitions, triggers, authZ |
| PHASE-RD-13 | **Error Scenarios per UC**: Mỗi UC liệt kê error scenario: condition, HTTP status, error code (RFC 7807 type), user message, system behavior (retry, rollback, audit). Align với DD error handling design. | MUST | Error handling completeness | Error scenario table per UC |
| PHASE-RD-14 | **Cross-Domain Dependencies**: Nếu UC phụ thuộc domain khác (ví dụ: D01 AuthZ cần D02 Manager scope), ghi rõ: dependency, interface needed, Q&A ID nếu chưa rõ, blocked scope. | MUST | Cross-domain traceability; architecture-rules.md | Cross-domain dependency table in RD |
| PHASE-RD-15 | **RD Self-Check trước Review**: [ ] Upstream approved [ ] UC ID format [ ] 11 sections per UC [ ] BR separate FR, BR-ID, source [ ] AC Given/When/Then, coverage 5 types [ ] NFR measurable [ ] Data req logical, ownership [ ] AuthZ ref Permission Matrix, scope [ ] Traceability matrix 11 cols, bidirectional [ ] No design detail [ ] State def complete [ ] Error scenarios [ ] Cross-domain deps [ ] Metadata complete. | MUST | Gate readiness; quality-gates.md#rd | Self-check signed off; all items pass |

---

## Exceptions

| Exception ID | Rule ID | Lý do | Phạm vi | Thời hạn | Approver / Ngày | Status |
|---|---|---|---|---|---|---|
| (none) | — | — | — | — | — | — |

---

## Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-PHASE-RD v1.0 / Draft 2026-12-06 | **APPROVE RULES FOR REVIEW** | minhquyen3031994 | 2026-12-06 14:30 UTC+7 | Approved for AI Review with 15 other rule files |

> **Versioning per** `change-management-rules.md` GLOBAL-CM-10: Version chỉ tăng khi có Human Approve. AI Review PASS ≠ version bump.