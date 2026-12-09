# HRM — Shared Project Context

| Metadata | Giá trị |
| --- | --- |
| Document ID | HRM-SHARED-CTX |
| Version | 1.0 |
| Status | **Approved — Baseline** |
| Source | `ai/context/` (14 files) |
| Related Documents | [Global Rules](global-rules.md), [Technical Standard](technical-standard.md), [Phase Standard Structure](phase-standard-structure.md) |

---

## 1. Mục đích

File này là **entry point** cho Project Context dùng chung. Tham chiếu 14 context files trong `ai/context/` thay vì duplicate nội dung.

Mọi AI Agent (Claude Code, Codex, others) đọc file này trước để hiểu big picture, sau đó đọc file context chi tiết theo task.

---

## 2. Danh mục Context Files (14 files)

### 2.1 Global Context (8 files — áp dụng mọi domain)

| File | Trách nhiệm | Khi nào đọc | Status |
| --- | --- | --- | --- |
| `../ai/context/project-overview.md` | Mục tiêu dự án, phạm vi, phương pháp phát triển, hướng mở rộng | **Mọi task — đọc đầu tiên** | **Approved v1.0** |
| `../ai/context/business-context.md` | Domain nghiệp vụ, actor, phạm vi, quan hệ domain, luồng nghiệp vụ | Task Requirement/QA/RD/BD; cross-domain | **Approved v1.0** |
| `../ai/context/architecture.md` | Kiến trúc hệ thống, module, giao tiếp, authZ overview, hướng deployment | Task BD/DD/Code/Deployment; quyết định infra | **Approved v1.0** |
| `../ai/context/tech-stack.md` | Công nghệ đã xác nhận, version, mục đích, mục chưa quyết định | Scaffold, cấu hình, chọn thư viện, task DD | **Approved v1.0** |
| `../ai/context/glossary.md` | Thuật ngữ nghiệp vụ & kỹ thuật thống nhất | **Mọi task** — đặt tên nhất quán | **Approved v1.0** |
| `../ai/context/decision-log.md` | Quyết định đã duyệt có truy vết (ID, quyết định, lý do, nguồn, status, approver/ngày) | Impact analysis, change request, audit | **Approved v1.0** |
| `../ai/context/project-status.md` | Trạng thái thực tế dự án, phase, artifact, issue mở, xác nhận tiếp theo | Lập kế hoạch, báo cáo, kiểm tra gate | **Approved v1.0** |
| `../ai/context/development-workflow.md` | Luồng phase SDLC, input/output, gate, quy tắc handoff | **Mọi task** — hiểu chuyển phase | **Approved (as rule context) v1.0** |

### 2.2 Domain Context (5 files — mỗi domain 1 file)

| File | Domain | Trách nhiệm | Status |
| --- | --- | --- | --- |
| `../ai/context/domains/d01-auth-context.md` | D01 Authentication & Authorization | Quy tắc AuthN/AuthZ, model account, policy token, permission matrix, cross-domain link, open Q&A | **Approved v1.0** |
| `../ai/context/domains/d02-employee-context.md` | D02 Employee Management | Profile nhân viên, lifecycle, link tổ chức, quy tắc data scope, open questions | **Approved v1.0** |
| `../ai/context/domains/d03-organization-context.md` | D03 Organization Management | Hierarchy department/position, gán manager, open questions | **Approved v1.0** |
| `../ai/context/domains/d04-leave-context.md` | D04 Leave Management | Loại nghỉ, balance, tích hợp workflow, open questions | **Approved v1.0** |
| `../ai/context/domains/d05-workflow-context.md` | D05 Workflow Management | Thiết kế approval flow, phạm vi cấu hình, delegation, open questions | **Approved v1.0** |

### 2.3 Design Principles (1 file — approved for AI Review)

| File | Trách nhiệm | Khi nào đọc | Status |
| --- | --- | --- | --- |
| `../ai/context/design-principles.md` | Ranh giới BD/DD, audience, nguyên tắc viết, phạm vi MVP | Task BD/DD | **Approved — In AI Review v1.0** |

> **NOTE**: `design-principles.md` is **Approved — In AI Review** (Human Approved 2026-12-06 UTC+7 for AI Review). BD/DD tasks referencing this file should note it is not yet a Baseline (pending Independent Review + Human Approval baseline).

### 2.4 Requirement Context (1 file — approved as rule context)

| File | Trách nhiệm | Khi nào đọc | Status |
| --- | --- | --- | --- |
| `../ai/context/requirement-context.md` | Tiêu chuẩn phân tích yêu cầu & RD (audience, nguyên tắc, gate, template) | Task Requirement/QA/RD | **Approved (as rule context) v1.0** |

---

## 3. Cách sử dụng theo Task SDLC

| Task | Global Context bắt buộc | Domain Context |
| --- | --- | --- |
| Phân tích yêu cầu / Tạo QA | project-overview, business-context, requirement-context, development-workflow, glossary | Domain target |
| Tạo/Review RD | project-overview, business-context, architecture, tech-stack, requirement-context, development-workflow, glossary, decision-log | Domain target |
| Tạo/Review BD | project-overview, business-context, architecture, tech-stack, design-principles, development-workflow, glossary, decision-log | Domain target + domain liên quan (cross-domain) |
| Tạo/Review DD | project-overview, architecture, tech-stack, design-principles, glossary, decision-log | Domain target + domain liên quan |
| Implement/Review Code | architecture, tech-stack, coding-rules (`../ai/rules/phases/coding-rules.md`), decision-log | Domain target |
| Lập kế hoạch/Thực thi Test | testing-rules (`../ai/rules/phases/testing-rules.md`), project-status, decision-log | Domain target |
| Thiết kế/Review Deployment | architecture, tech-stack, development-workflow, decision-log | Domain liên quan |
| Phân tích Change Request | **Tất cả global context** + domain bị ảnh hưởng | Domain bị ảnh hưởng + domain liên quan |

> **Quy tắc**: Task跨 nhiều domain phải đọc tất cả Domain Context liên quan + Global Context.

---

## 4. Tham chiếu tài liệu nguồn

Context file **tham chiếu** chứ **không duplicate** source artifact.

| Loại nguồn | Format tham chiếu | Ví dụ |
| --- | --- | --- |
| Requirement | `REQ-D{domain}-{id}` | `REQ-D01-01` |
| Q&A | `QA-D{domain}-{id}` | `QA-D01-03` |
| RD | `RD-D{domain}-{id}` | `RD-D01-04` |
| BD | `BD-D{domain}-{id}` | `BD-D01-FN-01` |
| DD | `DD-D{domain}-{id}` | (pending) |
| Permission Matrix | `PERM-D{domain}-{id}` | `PERM-D01-AUTH` |
| ADR | `ADR-{number}` | (pending) |
| Approval Record | `Approval: {artifact} v{version} by {approver} on {date}` | `Approval: REQ-D01-AUTH v0.2 by Project Owner on 2026-12-06` |

---

## 5. Label trạng thái (Status Labels)

Mọi Context file và section lớn dùng các label sau:

| Label | Ý nghĩa |
| --- | --- |
| **Approved** | Artifact/quyết định đã Human Approved có evidence |
| **Implemented** | Code/infra đã implement và verified |
| **Pending Review** | Draft đã submit, chờ AI Review / Human Approval |
| **Draft** | Đang làm, chưa review |
| **Pending** | Thông tin chưa xác định; chờ Q&A trả lời hoặc phase sau |
| **Out of Scope** | Đã quyết định rõ không làm trong MVP hiện tại |
| **Proposed** | AI đề xuất, chờ human confirm |

---

## 6. Versioning & Maintenance

- **Version**: Mỗi file có Version trong frontmatter (ví dụ `1.0`, `1.1`).
- **Cập nhật**: Khi artifact đã duyệt thay đổi (RD → BD → DD), cập nhật Context file liên quan và tăng version.
- **Traceability**: Ghi thay đổi vào `../ai/context/decision-log.md` kèm Decision ID, lý do, evidence approval.
- **Không thay đổi lặng lẽ**: Không bao giờ sửa Context để match unapproved draft. Chỉ reflect trạng thái **Approved** hoặc **Implemented**.

---

## 7. Trạng thái tổng thể

**13/14 files Approved v1.0** (Human Approved 2026-12-06 Asia/Tokyo).

1 file (`design-principles.md`) đang **Draft — Pending Human Approval**.

---

## 8. Mẹo điều hướng

- Bắt đầu với `../ai/context/project-overview.md` để hiểu big picture.
- Dùng `../ai/context/glossary.md` khi gặp thuật ngữ lạ.
- Kiểm tra `../ai/context/decision-log.md` khi cần biết "tại sao quyết định này?".
- Kiểm tra `../ai/context/project-status.md` khi cần biết "thực tế đã làm được gì?".
- Đọc Domain Context trước khi làm việc domain-specific.

---

## 9. Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
| --- | --- | --- | --- | --- |
| Independent Review S2.2 / 0.1 | **PASS** | Independent Reviewer | 2026-12-10 Asia/Tokyo | 13/13 items PASS; Remaining MUST FIX: None; NICE TO HAVE: 3 items |
| Human Approval S2.2 | **APPROVE S2.2** | Project Owner | 2026-12-10 Asia/Tokyo | User approval message in this conversation |