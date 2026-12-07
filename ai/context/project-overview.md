# Project Overview — HRM

| Metadata | Giá trị |
|---|---|
| Document ID | CTX-PROJECT-OVERVIEW |
| Version | 1.0 |
| Status | **Approved** |
| Source | Human-approved project charter (task §3.1); Implementation plan approval (conversation 2026-12-06); Skeleton baseline (SKEL-BASE-01 v1.0) |
| Related Documents | business-context.md, architecture.md, tech-stack.md, glossary.md, decision-log.md, project-status.md, ai/rules/project-rules.md |

---

## 1. Project Identity

| Item | Value |
|---|---|
| **Project Name** | HRM — Human Resource Management |
| **System Type** | Web Business Application |
| **Business Objective** | Hiệu quả hóa và chuẩn hóa nghiệp vụ quản trị nhân sự nội bộ |
| **Development Objective** | Thực hành và kiểm chứng AI-Driven SDLC |
| **Target Quality** | Chất lượng cấp độ demo nhưng đủ khả năng thực tế (foundation-standard with practical viability) |
| **Organization Scope** | Đơn lẻ (một công ty) |
| **System Language** | Tiếng Việt (UI, thông báo lỗi, báo cáo, v.v.) |
| **Document Language** | Tiếng Việt + thuật ngữ tiếng Anh/tiết Nhật song ngữ |
| **Data Policy** | Không sử dụng dữ liệu thực. Tất cả là dữ liệu giả lập (synthetic data) |
| **Deployment Strategy** | Local (Docker Compose) → AWS (CloudFormation, ECS Fargate, RDS, ALB, CloudFront, S3, CloudWatch) |
| **AI Agent Integration** | Xem xét ở giai đoạn mở rộng sau khi hoàn thành nền tảng HRM (Out of Scope cho MVP hiện tại) |

---

## 2. Business Goals

| Goal ID | Description | Success Indicator |
|---|---|---|
| BG-01 | Quản lý tập trung thông tin nhân viên, trực quan hóa cấu trúc tổ chức | Hoàn thành CRUD Employee/Department/Position, hiển thị phân cấp hoạt động |
| BG-02 | Triển khai quy trình phê duyệt qua workflow chung, áp dụng đầu tiên cho nghỉ phép | Leave request → Manager approve → chuyển trạng thái hoàn tất |
| BG-03 | Đảm bảo an ninh thông tin bằng RBAC và Data Scope theo vai trò | Integration test PASS: trả về 403/200 đúng theo Permission Matrix |
| BG-04 | Vận dụng gate AI Review + Human Approval trên toàn bộ quy trình phát triển, duy trì truy vết | Mọi artifact có bản ghi duyệt, Requirement ↔ Code theo dõi 2 chiều |

---

## 3. Development Scope (MVP / Phase 1)

### 3.1 In-Scope Domains

| Domain ID | Domain Name | Responsibility | Status |
|---|---|---|---|
| **D01** | Authentication & Authorization | Xác thực, tài khoản, RBAC+Data Scope, JWT, audit log | **RD Approved**, BD Pending Review |
| **D02** | Employee Management | Hồ sơ nhân viên, vòng đời, liên kết tổ chức | **Pending** (chưa có artifact duyệt) |
| **D03** | Organization Management | Phân cấp phòng ban/chức vụ, phân công quản lý | **Pending** (chưa có artifact duyệt) |
| **D04** | Leave Management | Loại nghỉ, dư đầu,申請/批准/取消 | **Pending** (chưa có artifact duyệt) |
| **D05** | Workflow Management | Cấu hình và thực thi luồng phê duyệt chung, ủy quyền | **Pending** (chưa có artifact duyệt) |

### 3.2 Out of Scope (Explicitly Excluded)

| Category | Items | Reason |
|---|---|---|
| **Attendance** | Chấm công, tập hợp thực tế, quản lý giờ thêm | Phase 2+ |
| **Payroll** | Tính lương, phiếu lương, quyết toán thuế, thuế | Phase 2+ |
| **Recruitment** | Tuyển dụng, ứng tuyển, selection, onboarding | Phase 2+ |
| **Performance** | Đặt mục tiêu, đánh giá, phản hồi, liên động thưởng | Phase 2+ |
| **AI Agent** | Tích hợp agent, tự động hóa, chatbot | Mở rộng sau khi HRM hoàn thành |
| **Advanced Auth** | MFA/2FA, SSO/OAuth2/LDAP, reset mật khẩu, tự đăng ký | D01 MVP không triển khai (QA-D01-18,19,20) |
| **Complex Workflow** | Phê duyệt nhiều cấp, điều kiện phân nhánh, song song, leo thang | D05 MVP chỉ đơn luồng phê duyệt |

---

## 4. Development Method

| Aspect | Approach |
|---|---|
| **Process** | Spec-Driven Development + Agentic Workflow + Quality Gates + Human-in-the-Loop |
| **SDLC Phases** | Requirement → Q&A → RD → BD → DD → Code → Test → Deployment |
| **Gates** | Mỗi phase: AI Review → Human Approval (chỉ PASS không đủ để chuyển phase) |
| **Traceability** | Requirement ↔ Q&A ↔ RD ↔ BD ↔ DD ↔ Code ↔ Test Case — liên kết 2 chiều bắt buộc |
| **Artifact Standards** | Markdown, heading có cấu trúc, Mermaid diagram, bảng, Document ID/Version/Status/Source bắt buộc |
| **Monorepo** | frontend/, backend/, docs/, ai/, infra/, tests/, .github/ |
| **Backend Architecture** | Modular Monolith (module theo domain, single deployable) |
| **API Style** | REST + OpenAPI 3.0 specification |
| **Database** | PostgreSQL chung, Flyway quản lý migration |

---

## 5. Key Decisions (Summary)

| Decision | Value | Source |
|---|---|---|
| Architecture | Modular Monolith (không phải microservices) | Task §3.5, architecture.md |
| AuthN | Email/password + JWT (HS256, 30min, no refresh) | QA-D01-02, REQ-D01-10 |
| AuthZ | RBAC (3 roles) + Data Scope (backend enforcement) | QA-D01-08,16, PERM-D01-AUTH |
| Account ↔ Employee | Optional 1:1, D02 owns FK, no auto-create | QA-D01-12, REQ-D01-20 |
| Department Manager | D03.departments.manager_employee_id → D02.employees | QA-D01-13, REQ-D01-21 |
| Brute-force | 5 failures/15min → 15min lockout per email | QA-D01-03, REQ-D01-11 |
| Password | BCrypt cost=12, min 12 chars, max 72 bytes, no complexity/expiry | QA-D01-01,07, REQ-D01-09,15 |
| Audit Log | Login success/failed, logout; 30d app log; no secrets | QA-D01-05, REQ-D01-13 |
| Token Revocation | Client clear + token_version on disable; no blacklist | QA-D01-06, REQ-D01-14 |
| Demo Accounts | 3 roles, env var passwords, local/test only | QA-D01-14, REQ-D01-22 |
| Public Endpoints | POST /api/auth/login, GET /api/health only | QA-D01-15, REQ-D01-23 |

---

## 6. Expansion Direction (Post-MVP)

| Area | Consideration |
|---|---|
| **Domains** | Attendance, Payroll, Recruitment, Performance — từng domain cần chu kỳ Requirement → Q&A → RD mới |
| **Auth** | MFA, SSO, password reset, admin tạo tài khoản, session management |
| **Workflow** | Phê duyệt nhiều cấp, điều kiện phân nhánh, ủy quyền, SLA/escalation |
| **Platform** | Triển khai production AWS (IaC, secrets, TLS, monitoring, backup/DR) |
| **AI Integration** | Agent hỗ trợ vận hành HR, Q&A chính sách, phát hiện bất thường — phase dự án riêng |
| **Multi-tenancy** | Không trong scope hiện tại; cần architecture review (ADR) nếu yêu cầu |

---

## 7. Constraints & Principles

| Principle | Description |
|---|---|
| **No Guessing** | Quy tắc nghiệp vụ chưa rõ → tạo Q&A, dừng phần phụ thuộc cho đến khi có câu trả lời |
| **No Self-Approval** | AI không tự duyệt sản xuất của mình. Human Approval cần: người duyệt, thời gian, phạm vi, bằng chứng |
| **No Silent Changes** | Thay đổi baseline đã duyệt → Impact Analysis → Review lại → Duyệt lại |
| **Synthetic Data Only** | Không bao giờ dùng dữ liệu nhân viên thật, mật khẩu thật, secret thật |
| **Version Pinning** | Scaffold khi fix version, lưu lockfile. Chỉ nâng cấp sau khi xác nhận tương thích |
| **Secrets Outside Git** | Quản lý bằng .env, AWS Secrets Manager, biến môi trường. Cấm commit |

---

## 8. Related Documents

- [Business Context](business-context.md) — Chi tiết domain, actor, scope
- [Architecture](architecture.md) — Cấu hình hệ thống, module, hướng AWS
- [Technology Stack](tech-stack.md) — Công nghệ áp dụng, version, mục chưa quyết định
- [Glossary](glossary.md) — Định nghĩa thuật ngữ
- [Decision Log](decision-log.md) — Danh sách quyết định đã duyệt
- [Project Status](project-status.md) — Trạng thái thực tế
- [Domain Contexts](domains/) — Cơ sở tri thức nghiệp vụ từng domain