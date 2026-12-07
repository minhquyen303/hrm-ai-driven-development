# AI Context — Dự án HRM

| Metadata | Giá trị |
|---|---|
| Document ID | CTX-README |
| Version | 0.1 |
| Status | Draft — Pending Independent Review |
| Related Documents | Tất cả file trong thư mục này và `domains/` |
| Owner | AI Assistant |
| Updated | 2026-12-06 Asia/Tokyo |

---

## 1. Mục đích

Thư mục này chứa **Project Context** (bối cảnh dự án) cho HRM (Human Resource Management — Quản trị nhân sự). Context cung cấp cơ sở kiến thức ổn định, dễ đọc cho con người, giúp cả con người và AI agent hiểu rõ domain nghiệp vụ, kiến trúc, lựa chọn công nghệ, quyết định và trạng thái hiện tại trước khi thực hiện bất kỳ tác vụ SDLC nào (phân tích yêu cầu, thiết kế, coding, testing, review, deployment).

Context **không phải** là Requirements Definition (RD), Basic Design (BD), Detailed Design (DD), hay source code. Nó là nền tảng chung mà tất cả các artifact đó tham chiếu.

---

## 2. Danh mục file

### 2.1 Global Context (áp dụng cho tất cả domain)

| File | Trách nhiệm | Khi nào đọc |
|---|---|---|
| `project-overview.md` | Mục tiêu dự án, phạm vi, phương pháp phát triển, hướng mở rộng | Mọi task — đọc file đầu tiên |
| `business-context.md` | Domain nghiệp vụ, actor, phạm vi, quan hệ domain, luồng nghiệp vụ | Task Requirement/QA/RD/BD; làm việc cross-domain |
| `architecture.md` | Kiến trúc hệ thống, cấu trúc module, giao tiếp, tổng quan authZ, hướng deployment | Task BD/DD/Code/Deployment; quyết định infra |
| `tech-stack.md` | Công nghệ đã xác nhận, version, mục đích, mục chưa quyết định | Scaffold, cấu hình, chọn thư viện, task DD |
| `glossary.md` | Thuật ngữ nghiệp vụ & kỹ thuật thống nhất | Mọi task — dùng để đặt tên nhất quán |
| `decision-log.md` | Quyết định đã duyệt có truy vết (ID, quyết định, lý do, nguồn, status, người duyệt/ngày) | Impact analysis, change request, audit |
| `project-status.md` | Trạng thái thực tế dự án, trạng thái phase, artifact, issue mở, xác nhận tiếp theo | Lập kế hoạch, báo cáo, kiểm tra gate |
| `requirement-context.md` | Tiêu chuẩn phân tích yêu cầu & RD (audience, nguyên tắc, gate, template) | Task Requirement/QA/RD |
| `development-workflow.md` | Luồng phase SDLC, input/output, gate, quy tắc handoff | Mọi task — hiểu chuyển phase |
| `design-principles.md` | Ranh giới BD/DD, audience, nguyên tắc viết, phạm vi MVP | Task BD/DD |

### 2.2 Domain Context (mỗi domain một file)

| File | Domain | Trách nhiệm |
|---|---|---|
| `domains/d01-auth-context.md` | D01 Authentication & Authorization | Quy tắc AuthN/AuthZ, model account, policy token, tóm tắt permission matrix, cross-domain link, open Q&A |
| `domains/d02-employee-context.md` | D02 Employee Management | Profile nhân viên, lifecycle, link tổ chức, quy tắc data scope, open questions |
| `domains/d03-organization-context.md` | D03 Organization Management | Hierarchy department/position, gán manager, open questions |
| `domains/d04-leave-context.md` | D04 Leave Management | Loại nghỉ, balance, tích hợp workflow, open questions |
| `domains/d05-workflow-context.md` | D05 Workflow Management | Thiết kế approval flow, phạm vi cấu hình, delegation, open questions |

---

## 3. Cách sử dụng

### 3.1 Global vs Domain Context

- **Global Context** = hằng số cấp dự án (stack, kiến trúc, phạm vi nghiệp vụ, quyết định, trạng thái). Đọc trước cho mọi task.
- **Domain Context** = kiến thức riêng domain (entity, rule, function, open questions). Đọc file domain liên quan cho task thuộc domain đó.

> **Quy tắc**: Task跨 nhiều domain phải đọc tất cả Domain Context liên quan + Global Context.

### 3.2 Xác định Context cần đọc theo task SDLC

| Task | Global Context bắt buộc | Domain Context |
|---|---|---|
| Phân tích yêu cầu / Tạo QA | project-overview, business-context, requirement-context, development-workflow, glossary | Domain target |
| Tạo/Review RD | project-overview, business-context, architecture, tech-stack, requirement-context, development-workflow, glossary, decision-log | Domain target |
| Tạo/Review BD | project-overview, business-context, architecture, tech-stack, design-principles, development-workflow, glossary, decision-log | Domain target + domain liên quan (cross-domain) |
| Tạo/Review DD | project-overview, architecture, tech-stack, design-principles, glossary, decision-log | Domain target + domain liên quan |
| Implement/Review Code | architecture, tech-stack, coding-rules (ai/rules/), decision-log | Domain target |
| Lập kế hoạch/Thực thi Test | testing-rules (ai/rules/), project-status, decision-log | Domain target |
| Thiết kế/Review Deployment | architecture, tech-stack, development-workflow, decision-log | Domain liên quan |
| Phân tích Change Request | Tất cả global context + domain bị ảnh hưởng | Domain bị ảnh hưởng + domain liên quan |

### 3.3 Tham chiếu tài liệu nguồn

Context file **tham chiếu** chứ **không duplicate** source artifact. Dùng quy ước:

| Loại nguồn | Format tham chiếu | Ví dụ |
|---|---|---|
| Requirement | `REQ-D{domain}-{id}` | `REQ-D01-01` |
| Q&A | `QA-D{domain}-{id}` | `QA-D01-03` |
| RD | `RD-D{domain}-{id}` | `RD-D01-04` |
| BD | `BD-D{domain}-{id}` | `BD-D01-FN-01` |
| DD | `DD-D{domain}-{id}` | (pending) |
| Permission Matrix | `PERM-D{domain}-{id}` | `PERM-D01-AUTH` |
| ADR | `ADR-{number}` | (pending) |
| Approval Record | `Approval: {artifact} v{version} by {approver} on {date}` | `Approval: REQ-D01-AUTH v0.2 by Project Owner on 2026-12-06` |

> **Không** copy toàn bộ requirement text, use case table, design detail vào Context. Chỉ link đến artifact nguồn.

### 3.4 Label trạng thái

Mọi Context file và section lớn dùng các label sau:

| Label | Ý nghĩa |
|---|---|
| **Approved** | Artifact/quyết định đã Human Approved có evidence |
| **Implemented** | Code/infra đã implement và verified |
| **Pending Review** | Draft đã submit, chờ AI Review / Human Approval |
| **Draft** | Đang làm, chưa review |
| **Pending** | Thông tin chưa xác định; chờ Q&A trả lời hoặc phase sau |
| **Out of Scope** | Đã quyết định rõ không làm trong MVP hiện tại |
| **Proposed** | AI đề xuất, chờ human confirm |

---

## 4. Versioning & Maintenance

- **Version**: Mỗi file có Version trong frontmatter (ví dụ `0.1`, `0.2`).
- **Cập nhật**: Khi artifact đã duyệt thay đổi (RD → BD → DD), cập nhật Context file liên quan và tăng version.
- **Traceability**: Ghi thay đổi vào `decision-log.md` kèm Decision ID, lý do, evidence approval.
- **Không thay đổi lặng lẽ**: Không bao giờ sửa Context để match unapproved draft. Chỉ reflect trạng thái **Approved** hoặc **Implemented**.

---

## 5. Trạng thái Context hiện tại

| File | Version | Status | Last Updated |
|---|---|---|---|
| project-overview.md | 1.0 | **Approved** | 2026-12-06 |
| business-context.md | 1.0 | **Approved** | 2026-12-06 |
| architecture.md | 1.0 | **Approved** | 2026-12-06 |
| tech-stack.md | 1.0 | **Approved** | 2026-12-06 |
| glossary.md | 1.0 | **Approved** | 2026-12-06 |
| decision-log.md | 1.0 | **Approved** | 2026-12-06 |
| project-status.md | 1.0 | **Approved** | 2026-12-06 |
| requirement-context.md | 1.0 | Approved (as rule context) | 2026-12-06 |
| development-workflow.md | 1.0 | Approved (as rule context) | 2026-12-06 |
| design-principles.md | 1.0 | Draft — Pending Human Approval | 2026-12-06 |
| domains/d01-auth-context.md | 1.0 | **Approved** | 2026-12-06 |
| domains/d02-employee-context.md | 1.0 | **Approved** | 2026-12-06 |
| domains/d03-organization-context.md | 1.0 | **Approved** | 2026-12-06 |
| domains/d04-leave-context.md | 1.0 | **Approved** | 2026-12-06 |
| domains/d05-workflow-context.md | 1.0 | **Approved** | 2026-12-06 |

> **Trạng thái tổng thể Context**: **Approved v1.0** — Human Approved (Project Owner / 2026-12-06 Asia/Tokyo)

---

## 6. Mẹo điều hướng

- Bắt đầu với `project-overview.md` để hiểu big picture.
- Dùng `glossary.md` khi gặp thuật ngữ lạ.
- Kiểm tra `decision-log.md` khi cần biết "tại sao quyết định này?".
- Kiểm tra `project-status.md` khi cần biết "thực tế đã làm được gì?".
- Đọc Domain Context trước khi làm việc domain-specific.