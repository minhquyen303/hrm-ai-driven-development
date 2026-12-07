# Decision Log — HRM

| Metadata | Giá trị |
|---|---|
| Document ID | CTX-DECISION-LOG |
| Version | 1.0 |
| Status | **Approved** |
| Source | Human-approved project charter (task §3.1–3.5); D01 approved artifacts approval records; Implementation plan approval (conversation 2026-12-06) |
| Related Documents | project-overview.md, business-context.md, architecture.md, tech-stack.md, project-status.md, ai/rules/sdlc-rules.md |

---

## 1. Decision Record Format

| Column | Description |
|---|---|
| **Decision ID** | Stable identifier (DEC-XXX) |
| **Decision** | Nội dung quyết định (quyết định gì) |
| **Reason** | Lý do/bối cảnh (tại sao quyết định đó) |
| **Source** | Nguồn thông tin (cuộc hội thoại, tài liệu, bản ghi duyệt...) |
| **Status** | Approved / Proposed / Pending / Superseded |
| **Approved By / Date** | Người duyệt và thời gian duyệt (có timezone). Không có bằng chứng thì để trống. |

> **Principle**: Chỉ những quyết định có Human Approval rõ ràng mới là **Approved**. Đề xuất của AI là **Proposed**. Chưa quyết định là **Pending**. Quyết định cũ bị ghi đè thì chuyển thành **Superseded**, giữ lại lịch sử.

---

## 2. Project Charter Decisions (Task §3.1–3.5)

| Decision ID | Decision | Reason | Source | Status | Approved By / Date |
|---|---|---|---|---|---|
| DEC-001 | Project: HRM (Human Resource Management) | Phát triển hệ thống quản trị nhân sự nội bộ | Task §3.1 | **Approved** | Project Owner (minhquyen3031994) / 2026-12-06 Asia/Tokyo |
| DEC-002 | System Type: Web Business Application | Ứng dụng nghiệp vụ dựa trên trình duyệt | Task §3.1 | **Approved** | Project Owner / 2026-12-06 |
| DEC-003 | Business Objective: Hiệu quả hóa & chuẩn hóa quản trị nhân sự nội bộ | Thiết lập business goal rõ ràng | Task §3.1 | **Approved** | Project Owner / 2026-12-06 |
| DEC-004 | Development Objective: Thực hành & kiểm chứng AI-Driven SDLC | Quy trình phát triển bản thân cũng là mục tiêu kiểm chứng | Task §3.1 | **Approved** | Project Owner / 2026-12-06 |
| DEC-005 | Development Method: Spec-Driven + Agentic Workflow + Quality Gates + Human-in-the-Loop | Quy trình requirement-driven, gate control, human final approval | Task §3.1 | **Approved** | Project Owner / 2026-12-06 |
| DEC-006 | Target Quality: Demo level nhưng thực tế (foundation-standard with practical viability) | Không over-engineer enterprise quality, demo thực tế | Task §3.1 | **Approved** | Project Owner / 2026-12-06 |
| DEC-007 | Organization Scope: Single company (一社) | Không multi-tenant | Task §3.1 | **Approved** | Project Owner / 2026-12-06 |
| DEC-008 | System Language: Tiếng Việt | UI, message, báo cáo bằng tiếng Việt | Task §3.1 | **Approved** | Project Owner / 2026-12-06 |
| DEC-009 | Document Language: Tiếng Việt + thuật ngữ EN/JP song ngữ | Phù hợp ngôn ngữ làm việc của team | Task §3.1 | **Approved** | Project Owner / 2026-12-06 |
| DEC-010 | Data Policy: Không dùng dữ liệu thật, toàn bộ synthetic data | Bảo mật & privacy | Task §3.1 | **Approved** | Project Owner / 2026-12-06 |
| DEC-011 | Deployment: Local (Docker Compose) trước, sau đó AWS | Chiến lược deploy từng giai đoạn | Task §3.1 | **Approved** | Project Owner / 2026-12-06 |
| DEC-012 | AI Agent Integration: Xem xét phase mở rộng sau HRM done | Out of scope MVP hiện tại | Task §3.1 | **Approved** | Project Owner / 2026-12-06 |
| DEC-013 | Domains: D01 Auth, D02 Employee, D03 Organization, D04 Leave, D05 Workflow | Giới hạn 5 domain | Task §3.2 | **Approved** | Project Owner / 2026-12-06 |
| DEC-014 | Out of Scope: Attendance, Payroll, Recruitment, Performance, AI Agent, mở rộng chưa xác định | Loại bỏ rõ ràng để tránh scope creep | Task §3.2 | **Approved** | Project Owner / 2026-12-06 |
| DEC-015 | Department Structure: Cơ bản hỗ trợ phân cấp cha-con | Yêu cầu cơ bản tổ chức | Task §3.3 | **Approved** | Project Owner / 2026-12-06 |
| DEC-016 | User-Role Binding: 1 account = 1 role (không multi-role) | Đơn giản & rõ ràng permission model | Task §3.3 | **Approved** | Project Owner / 2026-12-06 |
| DEC-017 | Workflow Approach: Thiết kế workflow chung, áp dụng đầu cho leave request | Cơ sở phê duyệt tái sử dụng | Task §3.3 | **Approved** | Project Owner / 2026-12-06 |
| DEC-018 | Approval Process: Chỉ 1 cấp phê duyệt | MVP đơn giản hóa | Task §3.3 | **Approved** | Project Owner / 2026-12-06 |
| DEC-019 | Actors: Admin, HR, Manager, Employee | Mô hình 4 actor | Task §3.4 | **Approved** | Project Owner / 2026-12-06 |
| DEC-020 | Architecture: Modular Monolith | Single deployable, domain isolation | Task §3.5 | **Approved** | Project Owner / 2026-12-06 |
| DEC-021 | Frontend: React + TypeScript | Modern SPA tech stack | Task §3.5 | **Approved** | Project Owner / 2026-12-06 |
| DEC-022 | UI Library: Material UI (MUI) | Thống nhất component library | Task §3.5 | **Approved** | Project Owner / 2026-12-06 |
| DEC-023 | Backend: Java + Spring Boot | Enterprise standard, type safety | Task §3.5 | **Approved** | Project Owner / 2026-12-06 |
| DEC-024 | API Communication: REST API | Tương tác, tooling tốt | Task §3.5 | **Approved** | Project Owner / 2026-12-06 |
| DEC-025 | Database: PostgreSQL shared | Single DB, vận hành đơn giản | Task §3.5 | **Approved** | Project Owner / 2026-12-06 |
| DEC-026 | Database Migration: Flyway | Version control, rollback possible | Task §3.5 | **Approved** | Project Owner / 2026-12-06 |
| DEC-027 | Authentication: Spring Security + JWT | Stateless, standard | Task §3.5 | **Approved** | Project Owner / 2026-12-06 |
| DEC-028 | Authorization: RBAC + Data Scope | Kiểm soát 2 lớp: role + data range | Task §3.5 | **Approved** | Project Owner / 2026-12-06 |
| DEC-029 | API Specification: OpenAPI / Swagger | Contract-driven, auto-generation | Task §3.5 | **Approved** | Project Owner / 2026-12-06 |
| DEC-030 | Local Environment: Docker Compose | Giảm thiểu environment drift | Task §3.5 | **Approved** | Project Owner / 2026-12-06 |
| DEC-031 | Backend Testing: JUnit + Mockito | Spring standard | Task §3.5 | **Approved** | Project Owner / 2026-12-06 |
| DEC-032 | Frontend Testing: Vitest | Vite integration, fast | Task §3.5 | **Approved** | Project Owner / 2026-12-06 |
| DEC-033 | E2E Testing: Playwright | Browser automation, cross-browser | Task §3.5 | **Approved** | Project Owner / 2026-12-06 |
| DEC-034 | Source Control: Git + GitHub | Standard, CI/CD integration | Task §3.5 | **Approved** | Project Owner / 2026-12-06 |
| DEC-035 | CI/CD: GitHub Actions | GitHub native, flexible | Task §3.5 | **Approved** | Project Owner / 2026-12-06 |
| DEC-036 | Cloud: AWS | Track record, services rich | Task §3.5 | **Approved** | Project Owner / 2026-12-06 |

---

## 3. D01 Authentication & Authorization Decisions (Approved Artifacts)

| Decision ID | Decision | Reason | Source | Status | Approved By / Date |
|---|---|---|---|---|---|
| DEC-101 | Login: email + password (POST /api/auth/login) | Simple, standard | REQ-D01-01, QA-D01-01 | **Approved** | Project Owner / 2026-12-06 |
| DEC-102 | Password Hash: BCrypt cost=12 | Strength & performance balance | QA-D01-01, REQ-D01-09 | **Approved** | Project Owner / 2026-12-06 |
| DEC-103 | JWT: HS256, Access Token 30min, no refresh | Simple impl, short-lived reduces risk | QA-D01-02, REQ-D01-10 | **Approved** | Project Owner / 2026-12-06 |
| DEC-104 | JWT Signing Key: ≥256-bit env var, AWS Secrets Manager | Secret separation | QA-D01-02, REQ-D01-10 | **Approved** | Project Owner / 2026-12-06 |
| DEC-105 | Roles: ADMIN, MANAGER, EMPLOYEE (single role/account) | Clear permission model | QA-D01-09, REQ-D01-17 | **Approved** | Project Owner / 2026-12-06 |
| DEC-106 | Brute-force: 5 fails/15min → 15min lockout (per email) | Attack mitigation & UX balance | QA-D01-03, REQ-D01-11 | **Approved** | Project Owner / 2026-12-06 |
| DEC-107 | HTTPS: Production required (ALB/CloudFront termination), local HTTP allowed | Environment difference accepted | QA-D01-04, REQ-D01-12 | **Approved** | Project Owner / 2026-12-06 |
| DEC-108 | CORS: Allowed origins only, no wildcard | Security | QA-D01-04, REQ-D01-12 | **Approved** | Project Owner / 2026-12-06 |
| DEC-109 | CSP: Restrictive policy | XSS mitigation | QA-D01-04, REQ-D01-12 | **Approved** | Project Owner / 2026-12-06 |
| DEC-110 | Bearer Header Auth: Authorization: Bearer <token> | Standard | QA-D01-04, REQ-D01-12 | **Approved** | Project Owner / 2026-12-06 |
| DEC-111 | Audit Log: LOGIN_SUCCESS, LOGIN_FAILED, LOGOUT, 30d retention, app log, no secrets | Compliance & debugging | QA-D01-05, REQ-D01-13 | **Approved** | Project Owner / 2026-12-06 |
| DEC-112 | Token Revocation: Logout = client clear + audit log, disable = token_version increment, no blacklist | Simple impl, stateless | QA-D01-06, REQ-D01-14 | **Approved** | Project Owner / 2026-12-06 |
| DEC-113 | Password Policy: Min 12 chars, max 72 bytes UTF-8, no complexity/expiry/history | BCrypt limit, ops simplicity | QA-D01-07, REQ-D01-15 | **Approved** | Project Owner / 2026-12-06 |
| DEC-114 | Permission Matrix: Resource×Action×Role (ALLOW/DENY/SCOPED), Default Deny | Explicit permission management | QA-D01-08, PERM-D01-AUTH | **Approved** | Project Owner / 2026-12-06 |
| DEC-115 | Data Scope: Admin=All, Manager=Managed, Employee=Self, backend enforced | Prevent data leakage | QA-D01-16, REQ-D01-24 | **Approved** | Project Owner / 2026-12-06 |
| DEC-116 | /api/me Response: accountId, email, role, status, employeeId(nullable) | Minimum identity info | QA-D01-10, REQ-D01-18 | **Approved** | Project Owner / 2026-12-06 |
| DEC-117 | Account Schema: id, email(CI unique), password_hash, role, status(ACTIVE/INACTIVE), timestamps, failed_login_count, failed_login_window_start, locked_until, token_version | Sufficient auth state | QA-D01-11, REQ-D01-19 | **Approved** | Project Owner / 2026-12-06 |
| DEC-118 | Account ↔ Employee: Optional 1:1, D02.employees.account_id FK UNIQUE nullable, no auto-create | Loose coupling, clear domain ownership | QA-D01-12, REQ-D01-20 | **Approved** | Project Owner / 2026-12-06 |
| DEC-119 | Account ↔ Department: No direct link, D03.departments.manager_employee_id FK → D02.employees | Org mgmt in D03, employee in D02 | QA-D01-13, REQ-D01-21 | **Approved** | Project Owner / 2026-12-06 |
| DEC-120 | Demo Accounts: 3 roles × 1 each, passwords in env vars, local/test only | Safe verification | QA-D01-14, REQ-D01-22 | **Approved** | Project Owner / 2026-12-06 |
| DEC-121 | Public Endpoints: POST /api/auth/login, GET /api/health only | Minimize attack surface | QA-D01-15, REQ-D01-23 | **Approved** | Project Owner / 2026-12-06 |
| DEC-122 | Forgot/Reset Password: Out of Scope | MVP simplification | QA-D01-18, REQ-D01-25 | **Approved** | Project Owner / 2026-12-06 |
| DEC-123 | Account Registration: Out of Scope (consider D02/Phase 2) | MVP simplification | QA-D01-19, REQ-D01-26 | **Approved** | Project Owner / 2026-12-06 |
| DEC-124 | MFA/2FA: Out of Scope | MVP simplification | QA-D01-20, REQ-D01-27 | **Approved** | Project Owner / 2026-12-06 |
| DEC-125 | Role Binding: Single Role per account — CORRECTS QA-CTX-05 baseline | All approved D01 artifacts (REQ-D01-AUTH v0.2, QA-D01-AUTH v0.2, RD-D01-AUTH v0.1, PERM-D01-AUTH v0.1, BD-D01-AUTH v0.2, DEC-105) consistently confirm single role. QA-CTX-05 in review prompt ("multi-role") appears to be a typo/error. Baseline corrected to match approved artifacts. | Independent Context Review (FND-001 resolution) | **Approved** | Project Owner / 2026-12-06 Asia/Tokyo |

---

## 4. Technical Implementation Decisions (Skeleton Baseline)

| Decision ID | Decision | Reason | Source | Status | Approved By / Date |
|---|---|---|---|---|---|
| DEC-201 | Spring Boot 3.5.16, Java 21, Maven Wrapper 3.9.12 | Stable, LTS | SKEL-BASE-01, pom.xml | **Implemented** | Project Owner (plan approval) / 2026-12-06 |
| DEC-202 | React 19.3.1, TypeScript 5.9.3, Vite 8.4.1 | Modern, fast | SKEL-BASE-01, package.json | **Implemented** | Project Owner / 2026-12-06 |
| DEC-203 | PostgreSQL 17.12-bookworm (Docker Compose) | Latest stable | SKEL-BASE-01, docker-compose.yml | **Implemented** | Project Owner / 2026-12-06 |
| DEC-204 | Flyway V1: SELECT 1 only (pipeline verification) | Business tables not created yet | SKEL-BASE-01, V1__verify_migration_pipeline.sql | **Implemented** | Project Owner / 2026-12-06 |
| DEC-205 | Spring Security: denyAll except GET /api/health | Least privilege | SKEL-BASE-01, SecurityConfiguration.java | **Implemented** | Project Owner / 2026-12-06 |
| DEC-206 | Health API: GET /api/health → 200 UP / 503 DOWN, no internal details | Monitoring, no info leak | SKEL-BASE-01, health.openapi.yaml | **Implemented** | Project Owner / 2026-12-06 |
| DEC-207 | Frontend: nginx SPA fallback + /api proxy | Same-origin, prod-like | SKEL-BASE-01, nginx.conf, vite.config.ts | **Implemented** | Project Owner / 2026-12-06 |
| DEC-208 | Docker: Multi-stage build, non-root, named volume persist | Security, persistence | SKEL-BASE-01, Dockerfiles | **Implemented** | Project Owner / 2026-12-06 |
| DEC-209 | .env.example + PowerShell init scripts | Secrets out of Git, auto-gen | SKEL-BASE-01, infra/local/*.ps1 | **Implemented** | Project Owner / 2026-12-06 |

---

## 5. Pending / Proposed Decisions (Not Yet Approved)

| Decision ID | Decision (Proposed) | Reason | Source | Status | Blocker |
|---|---|---|---|---|---|
| DEC-301 | MUI Version Selection | UI consistency | tech-stack.md §4 | **Proposed** | Human confirmation |
| DEC-302 | HTTP Client Library (axios / ky / fetch) | Frontend API layer | tech-stack.md §4 | **Proposed** | Human confirmation |
| DEC-303 | State Management (Zustand / Redux Toolkit / Context) | Global state | tech-stack.md §4 | **Proposed** | Human confirmation |
| DEC-304 | Integration Test Strategy (Testcontainers / separate DB) | How to run integration tests | tech-stack.md §4 | **Proposed** | Test phase |
| DEC-305 | Code Coverage Thresholds | Quality gate metrics | tech-stack.md §4 | **Proposed** | CI/CD design |
| DEC-306 | Production PostgreSQL Minor Version Pin | RDS design | tech-stack.md §4 | **Proposed** | AWS design |
| DEC-307 | JWT Key Rotation Strategy (Manual / Secrets Manager Auto) | Ops security | tech-stack.md §4 | **Proposed** | DD / Deployment design |
| DEC-308 | CSP Policy Details | Frontend security | tech-stack.md §4 | **Proposed** | DD |
| DEC-309 | CORS Allowlist Values (local / staging / prod) | Env-specific config | tech-stack.md §4 | **Proposed** | DD / Deployment |
| DEC-310 | API Versioning Strategy (/api/v1/ / header / media type) | Evolution management | tech-stack.md §4 | **Proposed** | DD |
| DEC-311 | Pagination Standard (cursor / offset-limit) | List API consistency | tech-stack.md §4 | **Proposed** | DD |
| DEC-312 | Error Response Format (RFC 7807 fields) | Error consistency | tech-stack.md §4 | **Proposed** | DD |
| DEC-313 | Date/Time Format (ISO 8601 UTC / timezone) | i18n readiness | tech-stack.md §4 | **Proposed** | DD |
| DEC-314 | Manager Scope Definition (Direct reports / Dept hierarchy / Combined) | QA-D01-21 | QA-D01-AUTH-BD | **Pending** | Human answer |
| DEC-315 | Manager Request Scope (Assigned only / Managed employees / Both) | QA-D01-22 | QA-D01-AUTH-BD | **Pending** | Human answer |
| DEC-316 | Unknown Email Brute-force Counter Storage (None / Separate store / Custom) | QA-D01-23 | QA-D01-AUTH-BD | **Pending** | Human answer |
| DEC-317 | D02 Employee Required Fields / Code Format / Lifecycle / Creators | D02-Q01 | business-context.md §6 | **Pending** | D02 Requirement phase |
| DEC-318 | D03 Dept Hierarchy Depth / Multi-assignment / Position Attrs / Multi-manager | D03-Q01 | business-context.md §6 | **Pending** | D03 Requirement phase |
| DEC-319 | D04 Leave Types / Grant Rules / Units / Carryover / Calendar / Cancel Rules | D04-Q01 | business-context.md §6 | **Pending** | D04 Requirement phase |
| DEC-320 | D05 Workflow Definition Granularity / Steps / Approver Rules / Delegation | D05-Q01 | business-context.md §6 | **Pending** | D05 Requirement phase |

---

## 6. Superseded Decisions

| Decision ID | Original Decision | Superseded By | Reason | Date |
|---|---|---|---|---|
| (none yet) | — | — | — | — |

---

## 7. Related Documents

- [Project Overview](project-overview.md) — Big picture of decisions
- [Business Context](business-context.md) — Decisions as business rules
- [Architecture](architecture.md) — Architecture decisions
- [Technology Stack](tech-stack.md) — Technology selection decisions
- [Project Status](project-status.md) — Implementation status
- [D01 Approved Artifacts](../requirements/d01-auth-requirement.md, ../qa/d01-auth-qa.md, ../rd/d01-auth-rd.md, ../design/permission-matrix-d01.md)
- [SDLC Rules](../rules/sdlc-rules.md) — Impact Analysis requirements