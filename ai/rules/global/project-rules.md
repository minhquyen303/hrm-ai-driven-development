# Project Rules — HRM

| Metadata | Giá trị |
|---|---|
| Document ID | GLOBAL-PROJ |
| Version | 1.0 |
| Status | **Approved — In AI Review** |
| Related Documents | `ai/context/project-overview.md`, `ai/context/architecture.md`, `ai/context/tech-stack.md`, `ai/context/business-context.md`, `ai/context/decision-log.md`, `ai/rules/README.md` |

---

## Mục đích

Định nghĩa quy tắc cấp dự án: phạm vi, baseline, constraints, nguyên tắc cốt lõi mà mọi phase, mọi artifact phải tuân thủ.

---

## Rules

| Rule ID | Rule | Level | Reason | Verification Method |
|---|---|---|---|---|
| GLOBAL-PROJ-01 | Tuân thủ phạm vi 5 Domain đã duyệt: D01 Auth & Authorization, D02 Employee Management, D03 Organization Management, D04 Leave Management, D05 Workflow Management. Không tự thêm domain mới. | MUST | Project charter DEC-013; tránh scope creep | Kiểm tra artifact/domain ID chỉ chứa D01–D05 |
| GLOBAL-PROJ-02 | Tuân thủ Out of Scope đã duyệt: Attendance, Payroll, Recruitment, Performance, AI Agent, Advanced Auth (MFA/SSO/OAuth2), Complex Workflow, Real Data. Không implement tính năng này ở MVP. | MUST | Project charter DEC-014; focus MVP | Kiểm tra artifact không chứa tính năng Out of Scope |
| GLOBAL-PROJ-03 | Giữ kiến trúc Modular Monolith (single deployable JAR + SPA), Monorepo, REST API, OpenAPI 3.0, PostgreSQL + Flyway, Spring Security + JWT + RBAC + Data Scope, Docker Compose local → AWS. Không tự đổi kiến trúc. | MUST | Architecture decisions DEC-020–030; stability | Kiểm tra backend/frontend structure, docker-compose, tech stack matches |
| GLOBAL-PROJ-04 | Chỉ sử dụng dữ liệu giả lập (synthetic data) cho mọi env: dev, test, demo. Không bao giờ dùng dữ liệu nhân viên thật, mật khẩu thật, secret thật. | MUST | Data Policy DEC-010; security-rules.md | Kiểm tra seed/fixture/test data không chứa PII thực |
| GLOBAL-PROJ-05 | Phát triển ở mức "foundation-standard with practical viability" (demo chất lượng nhưng đủ thực tế). Không over-engineer enterprise features chưa cần. | MUST | Target Quality DEC-006; practical viability | Review artifact: không có abstract factory, excessive patterns, premature optimization |
| GLOBAL-PROJ-06 | Không tự ý mở rộng chức năng, thêm use case, thay đổi business rule ngoài artifact đã duyệt. Mọi mở rộng cần CR + Impact Analysis + Human Approval. | MUST | Change management; change-management-rules.md GLOBAL-CM-01 | Kiểm tra CR tồn tại cho mọi thay đổi baseline |
| GLOBAL-PROJ-07 | Không chuyển công đoạn (Requirement→Q&A→RD→BD→DD→Code→Test→Deployment) khi chưa có AI Review PASS + Human Approval cho artifact phiên bản cụ thể. | MUST | SDLC Gates; quality-gates.md, development-workflow.md | Kiểm tra approval record tại artifact và ai/approvals/ |
| GLOBAL-PROJ-08 | Duy trì traceability 2 chiều: Requirement ↔ Q&A ↔ RD ↔ BD ↔ DD ↔ Code ↔ Test Case. Mọi artifact phải có traceability matrix. | MUST | Traceability policy; documentation-rules.md GLOBAL-DOC-06 | Kiểm tra traceability matrix trong artifact |
| GLOBAL-PROJ-09 | Phân biệt rõ 3 trạng thái thông tin: **Approved** (Human Approved, có evidence), **Proposed** (AI đề xuất, chờ confirm), **Pending/Open** (chưa rõ, chờ Q&A). Không gán Approved nếu thiếu bằng chứng. | MUST | documentation-rules.md GLOBAL-DOC-08; documentation-rules.md GLOBAL-DOC-04 | Kiểm tra status label trong artifact frontmatter |
| GLOBAL-PROJ-10 | Không tự phê duyệt sản phẩm của mình. AI Review chỉ báo finding, không sửa target. Human Approval cần: approver, decision, timestamp/timezone, scope, evidence. | MUST | AI Governance; review-rules.md PHASE-REVIEW-08; review-rules.md PHASE-REVIEW-05 | Kiểm tra approval record format |
| GLOBAL-PROJ-11 | Không thực hiện lệnh nguy hiểm (commit/push/merge/deploy, tạo AWS resource, xóa data, đổi secret) ngoài phạm vi được Human cho phép rõ ràng. | MUST | Safety; git-rules.md, security-rules.md | Kiểm tra git history, AWS console, secret rotation log |
| GLOBAL-PROJ-12 | Khi hoàn tất task, báo cáo: file thay đổi, đầu vào/traceability, kết quả kiểm tra thực tế, vấn đề còn mở, trạng thái Human Approval. Không tuyên bố kết quả chưa có bằng chứng. | MUST | Transparency; project-status.md | Kiểm tra task completion report |

---

## Exceptions

| Exception ID | Rule ID | Lý do | Phạm vi | Thời hạn | Approver / Ngày | Status |
|---|---|---|---|---|---|---|
| (none) | — | — | — | — | — | — |

---

## Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-GLOBAL-PROJ v1.0 / Draft 2026-12-06 | **APPROVE RULES FOR REVIEW** | minhquyen3031994 | 2026-12-06 14:30 UTC+7 | Approved for AI Review with 15 other rule files |

> **Versioning per** `change-management-rules.md` GLOBAL-CM-10: Version chỉ tăng khi có Human Approve. AI Review PASS ≠ version bump.