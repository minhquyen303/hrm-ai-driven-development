---
name: create-rd
description: "Sử dụng khi tạo hoặc sửa draft Requirements Definition từ Requirement và Q&A đã duyệt; áp dụng mọi domain HRM."
---

# create-rd

Áp dụng độc lập cho D01–D05 hoặc phạm vi liên domain; không cần chạy Skill tạo artifact trước nếu input đã có và hợp lệ. Khi bắt đầu, đọc AGENTS.md tại root, toàn bộ ai/context/, ai/rules/project-rules.md, **ai/rules/requirement-rules.md**, **ai/context/requirement-context.md**; đọc các rule chuyên đề theo bảng task trong AGENTS.md. Mọi đường dẫn trong Skill tính từ repository root.

Dùng gate (`ai/quality-gates.md`), Q&A (`ai/rules/requirement-rules.md`), traceability (`ai/rules/documentation-rules.md` GLOBAL-DOC-06, `ai/rules/review-rules.md` PHASE-REVIEW-10) và Impact Analysis (`ai/rules/change-management-rules.md` GLOBAL-CM-10), không định nghĩa policy nghiệp vụ mới. Chỉ dùng dữ liệu tổng hợp, không hardcode secret. Không tự commit, push, merge hoặc deploy. Tự chạy Skill khác không phải điều kiện để Skill này hoạt động; handoff chỉ là đề xuất task tiếp theo, không phải quyền vượt gate.

## 1. Purpose

Tạo RD **kiểm chứng được** và **đủ làm đầu vào BD** — tuân thủ **Human-readable, Business-first, Requirement-driven**.

## 2. Input

- Requirement đã **Human Approved** (đúng version)
- Q&A đã **Human Approved** (tất cả Confirmed, không còn Open/Answered chặn RD)
- Phạm vi domain (D01–D05)
- RD hiện có và Change Request (nếu sửa baseline đã approve)
- Context: `ai/context/requirement-context.md`, `ai/context/business-context.md`, `ai/context/architecture.md`, Permission Matrix (PERM-D{domain} Approved)

## 3. Preconditions

- Requirement/Q&A liên quan có **AI Review PASS + Human Approval** đúng phiên bản
- Không còn Q&A **Open** hoặc **Answered** (chưa Confirmed) chặn phạm vi RD
- Cross-domain dependency (FK direction, ownership) đã được xác nhận qua Q&A/PERM

## 4. Execution Steps

1. **Coverage Mapping**: Lập bảng mapping Requirement ID (REQ) + Q&A Confirmed → RD ID (xem `ai/templates/rd-template.md#1`). Mọi REQ approved phải có RD mapping.

2. **Viết Use Case** (bắt buộc đủ 11 section cho mỗi UC — xem `ai/rules/requirement-rules.md#3`):
   - Use Case ID / RD ID, Mục đích, Actor/Trigger, Precondition
   - **Business Flow (Main)** — các bước 1,2,3... có thứ tự
   - **Exception/Alternative Flow** — A1, A2...: Condition → HTTP Status + Audit + State Change
   - **Business Rules (BR)** — BR-ID + Logic + Nguồn (REQ/QA)
   - **Functional Requirements (FR)** — mapping từ Requirement
   - **Data Requirements** — Input/Output fields, validation, Entity/Table, Ownership (D01 owned vs D02/D03 read-only)
   - **Authorization** — Role, Data Scope (Admin=all, Manager=managed, Employee=self), Endpoint, Enforcement point (Backend Service layer)
   - **Postcondition** — State change sau thành công/thất bại
   - **Acceptance Criteria (AC)** — Given/When/Then hoặc Measurable, AC-ID, link RD + REQ/QA
   - **Nguồn yêu cầu** — REQ ID, Q&A Confirmed ID
   - *Cho phép N/A với lý do — không để trống*

3. **Tổng hợp Business Rules** (`ai/templates/rd-template.md#3`): BR-ID, Logic, Nguồn, UC liên quan

4. **Data Requirements tổng hợp** (`ai/templates/rd-template.md#4`):
   - Entity Owned by Domain: PK, FK, UNIQUE, CHECK, Enum, Index
   - Cross-domain Reference (Read-only): Entity, trường dùng, mục đích, FK Direction

5. **Authorization Requirements** (`ai/templates/rd-template.md#5`):
   - Tham chiếu PERM-D{domain} Approved
   - Data Scope Rules, Default Deny

6. **NFR Measurable** (`ai/templates/rd-template.md#6`): NFR-ID, RD ID, Yêu cầu, Cách đo/Mục tiêu, Nguồn Q&A Confirmed

7. **Constraints & Dependencies** (`ai/templates/rd-template.md#7`): Technical constraints, Cross-domain dependencies

8. **Out of Scope Explicit** (`ai/templates/rd-template.md#8`): REQ ID, Chức năng, Lý do, Phase sau

9. **Acceptance Criteria Tổng hợp** (`ai/templates/rd-template.md#9`): All AC từ Use Cases

10. **Traceability Matrix** (`ai/templates/rd-template.md#10`): Mermaid flowchart + Table đầy đủ (Requirement ↔ Q&A ↔ RD/AC ↔ BD ↔ DD ↔ Code ↔ Test ↔ Execution ↔ Review/Approval ↔ Coverage/Gap)

11. **Self-check**: Chạy `ai/checklists/requirement-review-checklist.md` (toàn bộ) trước khi nộp review.

12. **Lưu draft** tại `docs/rd/RD-D{domain}-{shortname}.md` theo `ai/templates/rd-template.md`.

13. **Chuẩn bị review-rd** — **KHÔNG tự chuyển BD**.

## 5. Output

- RD draft (`docs/rd/RD-D{domain}-{shortname}.md`) có:
  - Revision, Metadata đầy đủ
  - Coverage mapping REQ/QA → RD
  - Use Cases đầy đủ 11 section
  - Business Rules, Data Requirements, Authorization, NFR, Constraints, Out of Scope
  - AC tổng hợp, Traceability Matrix đầy đủ
  - Impact Analysis (nếu sửa baseline)
- AI Review report tại `ai/reviews/rd-{domain}-{revision}.md`

## 6. Quality Checklist

- [ ] Mọi REQ approved có RD mapping (không orphan)
- [ ] Mọi Q&A Confirmed có RD mapping
- [ ] Mọi Use Case đủ 11 section (N/A có lý do)
- [ ] Mọi AC dạng Given/When/Then hoặc Measurable, có AC-ID
- [ ] Mọi NFR có tiêu chí đo lượng, link Q&A Confirmed
- [ ] Business Rules tách riêng, có BR-ID, link nguồn
- [ ] Data Requirements: Owned entity + Cross-domain reference (FK direction, ownership)
- [ ] Authorization: Tham chiếu PERM Approved, Data Scope rõ, Default Deny, Enforcement=Backend
- [ ] Out of Scope có lý do cụ thể (không Pending/TBD)
- [ ] Traceability Matrix đầy đủ 2 chiều + Mermaid flowchart
- [ ] **Design Boundary tuân thủ**: Không class/method/API schema/SQL/DB design chi tiết/validation chi tiết/error code mapping/transaction/concurrency/sequence diagram chi tiết/frontend component design
- [ ] Không secret/dữ liệu thật
- [ ] Terminology theo glossary

## 7. Completion Criteria

- RD draft hoàn chỉnh, self-check passed
- **AI Review (review-rd) PASS**
- **Human Approval** cho RD (đúng version/scope)
- Chỉ sau đó mới chuyển `create-bd`

## 8. Stop Conditions

- Upstream (Requirement/Q&A) chưa duyệt đúng version
- Requirement thiếu hoặc thay đổi baseline chưa được cho phép (cần CR + Impact Analysis + Re-approval)
- Còn Q&A Open/Answered chặn phạm vi RD
- Cross-domain dependency chưa rõ (FK direction, ownership)
- Thiếu Human Approval: không chạy create-bd

## 9. Templates and Quality Gates

Đọc trước khi thực hiện; links tính từ repository root.

- **Gates**: `ai/quality-gates.md#rd`. Áp dụng thêm `#common`, `#decision`, `#approval`, `#failure`
- **Context**: `ai/context/requirement-context.md`
- **Rules**: `ai/rules/requirement-rules.md`, `ai/rules/project-rules.md` (GLOBAL-PROJ-06,08,09,10), `ai/rules/review-rules.md` (PHASE-REVIEW-05,07,08,10), `ai/rules/ai-governance-rules.md` (GLOBAL-AI-06,07), `ai/rules/documentation-rules.md` (GLOBAL-DOC-06), `ai/rules/change-management-rules.md` (GLOBAL-CM-10)
- **Templates**: `ai/templates/rd-template.md`, `ai/templates/traceability-matrix-template.md`, `ai/templates/review-report-template.md`
- **Checklist**: `ai/checklists/requirement-review-checklist.md`
- **Impact Analysis**: `ai/templates/impact-analysis-template.md`

*Chỉ link record hiện có nếu không thay đổi nội dung tương ứng.*