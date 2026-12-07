# Requirement Context

## Mục đích

Định nghĩa tiêu chuẩn phân tích yêu cầu (Requirement Analysis) và định nghĩa yêu cầu (Requirement Definition) cho dự án HRM. Context này đảm bảo các artifact Requirement, Q&A, RD được viết **Human-readable, Business-first, Requirement-driven** — dễ đọc cho khách hàng, BrSE, SE, Developer và Tester.

## Nguyên tắc cốt lõi

### 1. Đối tượng đọc (Audience-first)
| Đối tượng | Nhu cầu đọc | Cách trình bày |
|-----------|-------------|----------------|
| **Khách hàng / PO** | Hiểu vấn đề, mục tiêu, phạm vi, yêu cầu nghiệp vụ | Bảng tóm tắt, sơ đồ Mermaid, ngôn ngữ tự nhiên, ít thuật ngữ kỹ thuật |
| **BrSE / BA** | Phân tích, làm rõ, traceability, Q&A | ID ổn định, mapping table, business rules, exception cases |
| **SE / Developer** | Hiểu luồng, rule, data, AC để thiết kế BD/DD | Use case có pre/post condition, main/exception flow, AC dạng Given/When/Then |
| **Tester** | Thiết kế test case từ AC | AC kiểm chứng được, data requirements, authorization matrix |

### 2. Business-first approach
- **Vấn đề nghiệp vụ** dẫn dắt → **Yêu cầu chức năng** → **Business Rules** → **Acceptance Criteria**
- Không bắt đầu từ kỹ thuật (API, DB schema, class design) — đó là việc của BD/DD
- Ưu tiên: bảng quyết định, state transition, business flow diagram, scenario thực tế

### 3. Requirement-driven SDLC
```
Requirement Analysis → Q&A → Human Confirmation → Create RD → Self-check → Independent Review → Fix/Re-review → Human Approval → BD
```
- Mỗi công đoạn có **AI Review** + **Human Approval** trước khi chuyển bước
- AI Review chỉ báo cáo finding, **không tự sửa** artifact đang review
- Human Approval cần: người duyệt, quyết định, thời điểm/múi giờ, phạm vi, bằng chứng

### 4. Phân biệt rõ 5 loại artifact
| Artifact | Mục đích | Nội dung chính | Không chứa |
|----------|----------|----------------|------------|
| **Requirement** | Thu thập nhu cầu gốc | Mục tiêu, phạm vi, yêu cầu ban đầu, NFR khái quát, Q&A link | Thiết kế, luồng chi tiết, AC cụ thể |
| **Q&A** | Làm rõ điểm chưa rõ | Câu hỏi, lý do, phương án đề xuất, tác động, câu trả lời confirmed | Quyết định kỹ thuật (API, schema) |
| **RD** | Định nghĩa yêu cầu kiểm chứng được | Use case, Business Rules, AC, Data Requirements, Authorization, NFR measurable | Class, method, API schema, SQL, DB design |
| **BD** | Thiết kế tổng thể | Module, interface, data owner, luồng tổng thể, NFR mapping, ADR proposal | Chi tiết validation, error code, transaction, concurrency |
| **DD** | Thiết kế chi tiết để code | API spec, validation, authorization logic, error handling, transaction, schema, migration | Source code |

### 5. MVP Scope
- Chỉ thiết kế cho **MVP/Phase 1** — chức năng cốt lõi đủ dùng
- Out of Scope được ghi rõ với lý do, không để Pending
- Không suy đoán tính năng phase sau (để CR/phase 2)

### 6. Không tự quyết định nghiệp vụ
- Thiếu thông tin → Tạo Q&A → Dừng phần phụ thuộc
- Mâu thuẫn → Tạo Q&A + Impact Analysis → Xin Human决策
- Không biến "AI Recommendation" thành "Human Answer"

---

## Cấu trúc thư mục artifact

```
docs/
  requirements/     # Requirement (REQ-DXX-...)
  qa/               # Q&A (QA-DXX-...)
  rd/               # Requirement Definition (RD-DXX-...)
  bd/               # Basic Design (BD-DXX-...)
  dd/               # Detailed Design (DD-DXX-...)
  design/           # Permission Matrix, ADR, etc.
  api/              # OpenAPI spec
ai/
  context/          # Context files (this file, project-overview, business-context, tech-stack, architecture, glossary)
  rules/            # Rules (project-rules, requirement-rules, documentation-rules, security-rules, coding-rules, testing-rules, database-rules, git-rules, architecture-rules, change-management-rules, ai-governance-rules, phases/bd-rules, phases/dd-rules, phases/rd-rules, phases/review-rules, phases/coding-rules, phases/testing-rules, phases/requirement-rules)
  templates/        # Templates (requirement, qa, rd, bd, dd, review-report, traceability-matrix, test-case, change-request, impact-analysis)
  reviews/          # AI Review reports
  approvals/        # Human Approval records
  quality-gates.md  # Quality gates per stage
```

---

## Naming Convention

| Artifact | Document ID Pattern | Version |
|----------|---------------------|---------|
| Requirement | REQ-D{domain}-{shortname} | v0.1, v0.2... |
| Q&A | QA-D{domain}-{shortname} | v0.1, v0.2... |
| RD | RD-D{domain}-{shortname} | v0.1, v0.2... |
| BD | BD-D{domain}-{shortname} | v0.1, v0.2... |
| DD | DD-D{domain}-{shortname} | v0.1, v0.2... |
| Permission Matrix | PERM-D{domain}-{shortname} | v0.1, v0.2... |

- Domain: D01=Auth, D02=Employee, D03=Organization, D04=Leave, D05=Workflow
- ID là placeholder cục bộ, không áp chuẩn ID toàn dự án cho đến khi có quy ước chung

---

## Quality Gates (Tóm tắt từ ai/quality-gates.md)

| Gate | Input | Output | Review Checklist | Approval |
|------|-------|--------|------------------|----------|
| **Requirement** | Nhu cầu có nguồn, context | Requirement, Q&A link, source coverage, AI Review | Mục tiêu/actor/in-out scope, constraints, câu hỏi rõ; không tự quyết điểm thiếu | AI Review + Human Approval trước Q&A |
| **Q&A** | Requirement đã review/approve | Q&A, câu trả lời/nguồn, affected ID, AI Review | Không còn câu hỏi chặn RD; trả lời có evidence, tác động cập nhật | AI Review + Human Approval trước RD |
| **RD** | Requirement/Q&A đã approve | RD, AC/NFR, matrix, review-rd report | Đủ use case, rule, quyền/phạm vi, main/exception flow, AC kiểm chứng được; đủ cho BD | AI Review + Human Approval trước BD |

---

## Traceability Requirements

Mỗi artifact phải duy trì traceability hai chiều:
- **Requirement → Q&A**: Mỗi requirement có thể link đến Q&A làm rõ
- **Q&A → Requirement/RD/BD/DD**: Mỗi Q&A xác định artifact bị ảnh hưởng
- **RD → Requirement/Q&A**: Mỗi RD ID trace về REQ ID + Q&A ID
- **RD → AC/NFR**: Mỗi AC/NFR trace về RD ID
- **RD → BD/DD/Code/Test**: Forward traceability (Pending cho bước chưa tạo)

Matrix traceability bắt buộc có trong mỗi artifact (xem `traceability-matrix-template.md`).

---

## Review & Approval Record Format

Tất cả artifact phải có section **Review và Human Approval record** cuối file:

```markdown
| AI Review / target version | Human decision | Approver | Thời điểm + múi giờ | Evidence / phạm vi |
| --- | --- | --- | --- | --- |
| {{Review ID / link}} | {{Approve/Request changes/Reject}} | {{Tên người duyệt}} | {{YYYY-MM-DD TZ}} | {{Phạm vi review, version}} |
```

- Chỉ ghi khi có **quyết định thực tế** đúng phiên bản
- Template hoặc AI Review PASS **không phê duyệt** tài liệu sinh ra
- Thiếu bằng chứng → Pending

---

## Liên kết tài liệu

- **Rules**: `ai/rules/requirement-rules.md`, `ai/rules/project-rules.md` (GLOBAL-PROJ-06,08,09,10), `ai/rules/review-rules.md` (PHASE-REVIEW-05,07,08,10), `ai/rules/ai-governance-rules.md` (GLOBAL-AI-06,07), `ai/rules/documentation-rules.md` (GLOBAL-DOC-06), `ai/rules/change-management-rules.md` (GLOBAL-CM-10)
- **Templates**: `ai/templates/requirement-template.md`, `ai/templates/qa-template.md`, `ai/templates/rd-template.md`
- **Checklist**: `ai/checklists/requirement-review-checklist.md`
- **Skills**: `.agents/skills/analyze-requirement/`, `.agents/skills/create-rd/`, `.agents/skills/review-rd/`
- **Quality Gates**: `ai/quality-gates.md#requirement`, `#qa`, `#rd`