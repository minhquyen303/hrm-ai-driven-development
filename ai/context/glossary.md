# Glossary — HRM

| Metadata | Giá trị |
|---|---|
| Document ID | CTX-GLOSSARY |
| Version | 1.0 |
| Status | **Approved** |
| Source | Human-approved project charter (task §5.6); D01 approved artifacts (REQ-D01-AUTH v0.2, QA-D01-AUTH v0.2, RD-D01-AUTH v0.1, PERM-D01-AUTH v0.1, BD-D01-AUTH v0.2); Project rules & SDLC rules |
| Related Documents | project-overview.md, business-context.md, architecture.md, tech-stack.md, decision-log.md, domains/d01-auth-context.md, ai/rules/requirement-rules.md, ai/rules/project-rules.md, ai/rules/review-rules.md, ai/rules/ai-governance-rules.md, ai/rules/documentation-rules.md, ai/rules/change-management-rules.md |

---

## 1. Business Terms (Thuật ngữ nghiệp vụ)

| Term (EN) | Term (VN) | Definition | Source / Status |
|---|---|---|---|
| **Account** | Tài khoản / Account | Định danh số để truy cập hệ thống. Chứa email, password hash, single role, status, token version. D01 sở hữu. | REQ-D01-19, QA-D01-11 **Approved** |
| **Employee** | Nhân viên / Employee | Người thuộc công ty. Có profile (họ tên, liên lạc, ngày vào), employee code, lifecycle status, department, position, account link (account_id). D02 sở hữu. | Task §3.2 D02, QA-D01-12 **Approved (link only)** |
| **Department** | Phòng ban / Department | Đơn vị tổ chức. Tạo phân cấp qua quan hệ cha-con. Có thể gán 1 manager (manager_employee_id). D03 sở hữu. | Task §3.2 D03, QA-D01-13 **Approved (link only)** |
| **Position** | Chức vụ / Position | Master vai trò/nhiệm vụ (ví dụ: Trưởng phòng, Trưởng nhóm, Nhân viên). Gán cho nhân viên. D03 sở hữu. | PERM-D01-AUTH §5 **Approved** |
| **Manager** | Quản lý / Manager | Nhân viên có cấp dưới. Là tiêu chí xác định data scope "managed". Được xác định qua D03 manager_employee_id hoặc reporting line D02. **Định nghĩa chưa xác định (QA-D01-21)**. | QA-D01-08,16, PERM-D01-AUTH §3,6 **Approved (concept)** |
| **Leave Request** | Đơn xin nghỉ / Leave Request | Nhân viên tạo, workflow phê duyệt. Có loại nghỉ, thời gian, lý do, trạng thái (submitted/approved/rejected/cancelled). D04 sở hữu. | Task §3.2 D04 **Pending** |
| **Workflow** | Quy trình / Workflow | Được định nghĩa theo loại申請: các bước phê duyệt, quy tắc xác định approver, engine thực thi. Thiết kế chung, áp dụng đầu tiên cho D04. D05 sở hữu. | Task §3.2 D05 **Pending** |
| **Approver** | Người phê duyệt / Approver | Vai trò/người có quyền approve/reject ở step workflow. Thường là Manager. | Task §3.3 **Pending** |
| **Request** | 申請 / Request | Tổng gọi các nghiệp vụ đi qua workflow (nghỉ phép, tăng ca, thay đổi thông tin...). Được định nghĩa quyền chung trong PERM-D01-AUTH §6. | PERM-D01-AUTH §6 **Approved (generic)** |
| **Data Scope** | Phạm vi dữ liệu / Data Scope | Theo role: Admin=toàn công ty, Manager=quản lý trực tiếp, Employee=chỉ mình mình. Backend enforce. | QA-D01-16, REQ-D01-24 **Approved** |
| **Permission Matrix** | Ma trận quyền / Permission Matrix | Bảng định nghĩa Resource × Action × Role cho phép/từ chối/cho phép có scope. D01 đã xác định. | PERM-D01-AUTH v0.1 **Approved** |
| **Audit Log** | Nhật ký kiểm toán / Audit Log | Ghi nhận sự kiện auth (login success/failed, logout). App log, giữ 30 ngày. Không ghi password/JWT. | QA-D01-05, REQ-D01-13 **Approved** |

---

## 2. Technical Terms (Thuật ngữ kỹ thuật)

| Term | Definition | Source / Status |
|---|---|---|
| **RBAC** | Role-Based Access Control. Kiểm soát truy cập dựa trên role. HRM có 3 role: ADMIN/MANAGER/EMPLOYEE. | QA-D01-08, PERM-D01-AUTH §1 **Approved** |
| **Data Scope Enforcement** | Sau khi check permission, backend verify request target resource có trong data scope của user không, ngoài thì trả 403. | QA-D01-16, PERM-D01-AUTH §11 **Approved** |
| **JWT** | JSON Web Token. HS256, TTL 30 phút, không refresh. Claims: sub=accountId, role, token_version, exp. | QA-D01-02, REQ-D01-10 **Approved** |
| **Token Version** | Số nguyên version trên account. Khi disable account thì tăng, JWT cũ có token_version không khớp → 401. Không cần blacklist. | QA-D01-06, REQ-D01-14 **Approved** |
| **BCrypt** | Hàm hash mật khẩu. Cost factor = 12. Giới hạn input tối đa 72 bytes. | QA-D01-01, REQ-D01-09 **Approved** |
| **Brute-force Protection** | Cùng email, 15 phút sai 5 lần → lock 15 phút. Đăng nhập thành công reset counter. | QA-D01-03, REQ-D01-11 **Approved** |
| **Modular Monolith** | Single deployable app, tách module (package) theo domain nghiệp vụ, interface rõ ràng để loose coupling. | architecture.md **Approved** |
| **Monorepo** | Frontend, backend, docs, infra, test trong 1 Git repository. | project-overview.md **Approved** |
| **Flyway** | Tool migration DB có version. Format `V{version}__{description}.sql`. | tech-stack.md **Implemented** |
| **OpenAPI** | Định dạng spec REST API (cũ Swagger). HRM dùng 3.0.3. | docs/api/health.openapi.yaml **Implemented** |
| **Docker Compose** | Tool định nghĩa/khởi chạy multi-container (DB, backend, frontend) local. | docker-compose.yml **Implemented** |
| **CloudFormation** | AWS service IaC khai báo tài nguyên. HRM dùng cho production deploy. | architecture.md **Approved (design only)** |
| **ECS Fargate** | Serverless container runtime. Dùng cho backend production. | architecture.md **Approved (design only)** |
| **RDS PostgreSQL** | AWS managed PostgreSQL. Dùng cho production DB. | architecture.md **Approved (design only)** |
| **ALB** | Application Load Balancer. TLS termination, route đến ECS. | architecture.md **Approved (design only)** |
| **CloudFront + S3** | Phân phối static asset frontend (SPA). | architecture.md **Approved (design only)** |
| **Secrets Manager** | Quản lý an toàn secret production (DB password, JWT signing key...). | architecture.md **Approved (design only)** |

---

## 3. Process & SDLC Terms (Thuật ngữ quy trình & SDLC)

| Term | Definition | Source / Status |
|---|---|---|
| **Requirement** | Yêu cầu. Artifact ghi nhu cầu/vấn đề/mong đợi của stakeholder. ID: `REQ-D{domain}-{shortname}`. | requirement-context.md **Rule** |
| **Q&A** | Questions & Answers. Ghi câu hỏi về điểm chưa rõ/mâu thuẫn trong yêu cầu, chờ human trả lời xác định. ID: `QA-D{domain}-{shortname}`. | requirement-context.md **Rule** |
| **RD** | Requirements Definition. Định nghĩa use case, business rule, acceptance criteria (AC), NFR đến mức có thể implement. ID: `RD-D{domain}-{shortname}`. | requirement-context.md **Rule** |
| **BD** | Basic Design. Thiết kế tổng quan theo hướng function-driven, business-first. Màn hình, luồng xử lý, dữ liệu logic, trách nhiệm component, API/security boundary. KHÔNG định nghĩa class/method/schema vật lý. ID: `BD-D{domain}-{shortname}`. | design-principles.md **Rule (Draft)** |
| **DD** | Detailed Design. Sau BD approve. Định nghĩa API contract, validation, auth logic, error handling, transaction, physical schema, migration. ID: `DD-D{domain}-{shortname}`. | design-principles.md **Rule (Draft)** |
| **AI Review** | AI review artifact so với upstream deliverable, báo missing/conflict/risk. **KHÔNG tự approve**. | ai/rules/review-rules.md PHASE-REVIEW-02, PHASE-REVIEW-05; ai/rules/ai-governance-rules.md GLOBAL-AI-07 |
| **Human Approval** | Con người (Project Owner...) chính thức approve version cụ thể của artifact. Bắt buộc: approver, decision, datetime/timezone, scope, evidence. | ai/rules/review-rules.md PHASE-REVIEW-05, PHASE-REVIEW-08; ai/rules/ai-governance-rules.md GLOBAL-AI-06 |
| **Traceability** | Liên kết 2 chiều: Requirement ↔ Q&A ↔ RD ↔ BD ↔ DD ↔ Code ↔ Test Case. Mỗi artifact phải có matrix. | ai/rules/documentation-rules.md GLOBAL-DOC-06; ai/rules/review-rules.md PHASE-REVIEW-10 |
| **Impact Analysis** | Trước khi thay đổi: phân tích lý do, phạm vi ảnh hưởng, rủi ro, cách verify, có cần re-approve không. | ai/rules/change-management-rules.md GLOBAL-CM-10 |
| **Quality Gate** | Tiêu chuẩn đầu ra mỗi phase SDLC. AI Review + Human Approval bắt buộc. | ai/quality-gates.md **Rule** |
| **MVP** | Minimum Viable Product. Bộ tính năng tối thiểu demo được mức độ thực tế. HRM: D01–D05 basic features only. | project-overview.md **Approved** |
| **Out of Scope** | Item rõ ràng quyết định KHÔNG implement ở phase hiện tại. Ghi kèm lý do. | project-overview.md **Approved** |

---

## 4. Status Labels (Nhãn trạng thái)

| Label | Meaning |
|---|---|
| **Approved** | Human Approved, có evidence. |
| **Implemented** | Đã implement code/infra và verified. |
| **Pending Review** | Draft submitted, chờ AI Review / Human Approval. |
| **Draft** | Đang làm, chưa review. |
| **Pending** | Thông tin chưa xác định. Chờ Q&A trả lời hoặc phase sau. |
| **Out of Scope** | Đã quyết định rõ không làm trong MVP hiện tại. |
| **Proposed** | AI đề xuất, chờ human confirm. |

---

## 5. Domain IDs (Domain ID)

| ID | Domain Name (EN) | Domain Name (VN) |
|---|---|---|
| **D01** | Authentication & Authorization | Xác thực & Phân quyền |
| **D02** | Employee Management | Quản lý Nhân viên |
| **D03** | Organization Management | Quản lý Tổ chức |
| **D04** | Leave Management | Quản lý Nghỉ phép |
| **D05** | Workflow Management | Quản lý Workflow |

---

## 6. Artifact ID Patterns (Mẫu ID Artifact)

| Artifact | Pattern | Example |
|---|---|---|
| Requirement | `REQ-D{domain}-{shortname}` | `REQ-D01-AUTH` |
| Q&A | `QA-D{domain}-{shortname}` | `QA-D01-AUTH` |
| RD | `RD-D{domain}-{shortname}` | `RD-D01-AUTH` |
| BD | `BD-D{domain}-{shortname}` | `BD-D01-AUTH` |
| DD | `DD-D{domain}-{shortname}` | (pending) |
| Permission Matrix | `PERM-D{domain}-{shortname}` | `PERM-D01-AUTH` |
| ADR | `ADR-{number}` | (pending) |
| Context (this dir) | `CTX-{name}` | `CTX-GLOSSARY` |

> ID là placeholder cục bộ. Cho đến khi quy ước ID toàn dự án được xác định, dùng format này.

---

## 7. Related Documents

- [Project Overview](project-overview.md)
- [Business Context](business-context.md)
- [Architecture](architecture.md)
- [Technology Stack](tech-stack.md)
- [Decision Log](decision-log.md)
- [Domain Contexts](domains/)
- [Requirement Context](requirement-context.md)
- [Development Workflow](development-workflow.md)