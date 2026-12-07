# Architecture Rules — HRM

| Metadata | Giá trị |
|---|---|
| Document ID | GLOBAL-ARCH |
| Version | 1.1 |
| Status | **Approved — In AI Review** |
| Related Documents | `ai/rules/README.md`, `ai/rules/global/project-rules.md`, `ai/context/architecture.md`, `ai/context/tech-stack.md`, `ai/context/business-context.md`, `ai/context/design-principles.md`, `ai/context/decision-log.md` |

---

## Mục đích

Định nghĩa ràng buộc kiến trúc: Modular Monolith, domain boundaries, module responsibilities, dependency rules, backend ownership, communication patterns.

---

## Rules

| Rule ID | Rule | Level | Reason | Verification Method |
|---|---|---|---|---|
| GLOBAL-ARCH-01 | Tuân thủ **Modular Monolith**: Single deployable JAR (backend) + SPA (frontend). Module tách theo domain nghiệp vụ (D01–D05) tại package `com.hrm.{authentication,employee,organization,leave,workflow}`. Không tự tách microservice. | MUST | Architecture decision DEC-020; project-rules.md GLOBAL-PROJ-03 | Backend package structure matches domain modules |
| GLOBAL-ARCH-02 | **Domain Ownership**: Mỗi domain sở hữu business logic và data của mình. Domain khác truy cập qua **published interfaces** (service interface, DTO, event) — KHÔNG truy cập repository/table trực tiếp. **Interface contract được định nghĩa tại BD API Overview (design-time contract) và refined tại DD OpenAPI (implementation contract). DD KHÔNG thay đổi business meaning của interface đã approve ở BD.** | MUST | Architecture.md §3.2; loose coupling; FIND-RULES-003 resolution | Code scan: no cross-domain repository import, no cross-table write; interface traceability BD↔DD |
| GLOBAL-ARCH-03 | **No Direct Repository Access**: Module KHÔNG được gọi repository của module khác. KHÔNG write trực tiếp table của domain khác. Dùng service interface hoặc domain event. | MUST | Architecture.md §3.2 Rule 2; BD-D01-AUTH §5 | Static analysis: import check, SQL cross-table write check |
| GLOBAL-ARCH-04 | **D01 là AuthZ Hub**: D01 cung cấp permission evaluation (RBAC + Data Scope). Resource domains (D02–D05) cung cấp scope data (ví dụ: "managed employees") qua **DD OpenAPI endpoint** (đánh dấu `x-hrm-traceability.scopeInterface: true`). Không tạo ADR riêng cho MVP. | MUST | Architecture.md §3.2 Rule 3; BD-D01-AUTH §8, §11; FIND-RULES-004 resolution | DD OpenAPI defines scope interface; D01 calls DD endpoint, not D02 repo |
| GLOBAL-ARCH-05 | **Shared Kernel chỉ technical utilities**: Chỉ `platform/` (health, error handling, audit logging base, common DTO) được share. Không share business model, entity, repository, business logic. | MUST | Architecture.md §3.2 Rule 5; domain isolation | Platform package scan: no business entity, no domain logic |
| GLOBAL-ARCH-06 | **Communication**: Frontend ↔ Backend chỉ qua REST API (OpenAPI 3.0 spec tại `docs/api/`). JSON, Bearer JWT auth. Không gRPC, GraphQL, WebSocket ở MVP. | MUST | Architecture.md §5; tech-stack.md | OpenAPI spec exists; no other protocol in code |
| GLOBAL-ARCH-07 | **Database**: Single PostgreSQL instance chia sẻ. Mọi schema change qua **Flyway migration** versioned, per-domain folder (`db/migration/d01/`...). `hibernate.ddl-auto=validate`. Không auto-create/update. | MUST | Architecture.md §7; database-rules.md | Flyway migration files exist; ddl-auto=validate in config |
| GLOBAL-ARCH-08 | **Domain-Owned Tables**: Mỗi domain owns tables của mình. FK reference cho phép, cross-domain write CẤM. Soft delete preferred cho business entity (status column). | MUST | Architecture.md §7.1; database-rules.md | Schema: table owner clear; no cross-domain INSERT/UPDATE/DELETE |
| GLOBAL-ARCH-09 | **Backend chịu trách nhiệm bảo vệ nghiệp vụ**: Authorization (RBAC + Data Scope), Validation, Business Rule enforcement, Transaction boundary, Concurrency control — tất cả ở backend. Frontend chỉ UX, không phải security gate. | MUST | Business-context.md BR-CTX-02; security-rules.md | Code: authZ at service layer; validation at DTO + service |
| GLOBAL-ARCH-10 | **Không tự ý thêm dịch vụ, thư viện, kiến trúc chưa duyệt**: Thêm dependency/framework/service mới → Q&A/Impact Analysis → Human Approve → mới thêm. Version pinning bắt buộc. | MUST | Tech stack stability; tech-stack.md §5; project-rules.md | pom.xml/package.json: new dep có Decision ID, version pinned |

---

## Exceptions

| Exception ID | Rule ID | Lý do | Phạm vi | Thời hạn | Approver / Ngày | Status |
|---|---|---|---|---|---|---|
| (none) | — | — | — | — | — | — |

---

## Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-GLOBAL-ARCH v1.0 / Draft 2026-12-06 | **APPROVE RULES FOR REVIEW** | minhquyen3031994 | 2026-12-06 14:30 UTC+7 | Approved for AI Review with 15 other rule files |
| REVIEW-GLOBAL-ARCH v1.1 / Fix FIND-RULES-003, 004 | **FIX APPLIED** | AI Reviewer | 2026-12-06 16:00 UTC+7 | GLOBAL-ARCH-02: interface contract at BD API Overview + DD refine; GLOBAL-ARCH-04: DD OpenAPI scopeInterface, no ADR |

> **Versioning per** `change-management-rules.md` GLOBAL-CM-10: Version chỉ tăng khi có Human Approve. AI Review PASS ≠ version bump.