# Coding Rules — HRM

| Metadata | Giá trị |
|---|---|
| Document ID | PHASE-CODE |
| Version | 1.0 |
| Status | **Approved — In AI Review** |
| Related Documents | `ai/rules/README.md`, `ai/rules/phases/dd-rules.md`, `ai/rules/phases/testing-rules.md`, `ai/rules/global/architecture-rules.md`, `ai/rules/global/security-rules.md`, `ai/rules/global/git-rules.md`, `ai/rules/global/change-management-rules.md`, `ai/templates/coding-standard-template.md`, `ai/templates/dd-template.md`, `ai/templates/openapi-template.md`, `ai/quality-gates.md#code` |

---

## Mục đích

Định nghĩa quy tắc coding cho phase **Code**: backend (Spring Boot), frontend (React/TypeScript), common standards, traceability, quality gates.

---

## Rules

| Rule ID | Rule | Level | Reason | Verification Method |
|---|---|---|---|---|
| PHASE-CODE-01 | **Code từ DD + OpenAPI đã Human Approve**: Không implement từ DD chưa PASS + Human Approve. DD version, OpenAPI version ghi trong code (package-info.java, component header comment). **Trước khi implement, xác minh DD artifact đã review PASS + Human Approved đầy đủ PHASE-DD-01 đến DD-15 (xem `phases/dd-rules.md`, `quality-gates.md#dd`)**. | MUST | SDLC gate; quality-gates.md#code | Code: package-info.java has DD version; OpenAPI client generated from approved spec; DD completeness verified per phases/dd-rules.md and quality-gates.md#dd |
| PHASE-CODE-02 | **Backend Layer Separation**: Controller (HTTP mapping, DTO validation @Valid, delegate to Service), Service (business logic, transaction @Transactional, authorization check, domain rule), Repository (data access only, no business logic), Entity (JPA mapping, no logic), DTO (request/response, validation annotations), Mapper (DTO↔Entity). Không trộn layer. | MUST | Architecture-rules.md; coding-standard-template.md §2 | Static analysis: Controller→Service→Repository; no cross-layer call |
| PHASE-CODE-03 | **Backend DTO/Validation/Exception/Transaction/Security**: Request DTO: @Valid, Bean Validation annotations. Response DTO: no validation, readOnly fields marked. Exception: throw BusinessException/SystemException per hierarchy. Transaction: @Transactional trên Service method, isolation level per DD. Security: @PreAuthorize hoặc service-layer authZ check, không chỉ controller. | MUST | Coding-standard-template.md §3,4; security-rules.md | Code: DTO annotated; @Transactional on service; authZ at service |
| PHASE-CODE-04 | **Flyway cho Schema Change**: Mọi CREATE/ALTER/DROP table, column, index, constraint, data migration qua Flyway file `V{version}__{description}.sql` tại `db/migration/d{domain}/`. Không dùng `hibernate.ddl-auto=update/create`. Migration file review trước khi commit. | MUST | Database-rules.md; architecture-rules.md GLOBAL-ARCH-07 | Migration file exists for each schema change; ddl-auto=validate |
| PHASE-CODE-05 | **Không tự ý thêm Dependency**: Thêm library/framework → Q&A/Impact Analysis → Human Approve → version pin trong pom.xml/package.json + lockfile. Kiểm tra compatibility (Spring Boot ↔ library matrix). Security scan (dependency-check/npm audit) pass. | MUST | Tech-stack.md §5; project-rules.md GLOBAL-PROJ-03 | pom.xml/package.json: new dep has Decision ID, version pinned, lockfile updated |
| PHASE-CODE-06 | **Frontend: React 19 + TypeScript 5.9 + Vite 8.4 + MUI**: Component: function component + hooks. State: local (useState/useReducer), global (Context/Zustand/Redux Toolkit — per approved decision). API: typed client (generated from OpenAPI), error handling (try/catch, error boundary), loading state. Route: React Router v7. Theme: MUI ThemeProvider. | MUST | Tech-stack.md; coding-standard-template.md §4 | Code: TS strict mode; MUI components; typed API client |
| PHASE-CODE-07 | **Frontend Type Safety**: `strict: true` trong tsconfig. Hạn chế `any` — chỉ dùng khi integrate non-typed lib, có TODO comment. Không `@ts-ignore`/`@ts-expect-error` tùy tiện — phải có lý do ghi rõ. Interface/Type cho tất cả props, state, API response, event handler. | MUST | Coding-standard-template.md §4; type safety | tsc --noEmit: 0 error; any count minimal with TODO |
| PHASE-CODE-08 | **Frontend No Hardcode Secret**: Không hardcode API base URL, token, key trong code. Dùng env variable (`import.meta.env.VITE_API_BASE_URL`). Token lưu memory only (không localStorage/cookie). Auth context cung cấp token cho API client. | MUST | Security-rules.md GLOBAL-SEC-01; coding-standard-template.md | Grep: no hardcoded URL/token; env var used; token in memory |
| PHASE-CODE-09 | **Naming & Package Structure Consistency**: Backend: package `com.hrm.{domain}.{layer}` (controller, service, repository, entity, dto, mapper, exception, config). Class: PascalCase, suffix convention (Controller, Service, Repository, Entity, DTO, Mapper, Exception). Method: camelCase. Frontend: `src/modules/{domain}/{feature}`, component PascalCase, hook `use*` camelCase, type/interface PascalCase. | MUST | Coding-standard-template.md §3,4; consistency | Static analysis: naming convention check passes |
| PHASE-CODE-10 | **Không Refactor Ngoài Phạm Vi**: Chỉ sửa file liên quan đến task/DD. Không refactor code không liên quan (rename, reformat, extract method) trừ khi có task riêng. Không ghi đè thay đổi của user (uncommitted). | MUST | Git-rules.md GLOBAL-GIT-01, GLOBAL-GIT-04 | Git diff: only task-related files changed |
| PHASE-CODE-11 | **Không Che Giấu Build/Test Failure**: `mvnw verify` / `npm run build && npm test && npm run lint` phải PASS trước khi coi xong. Failure → fix → re-run. Không skip test, không `--no-verify`, không comment out failing test. | MUST | Quality; coding-rules.md (old) §12 | CI/local: build + test + lint all pass |
| PHASE-CODE-12 | **Tránh Code Trùng Lặp & Overengineering**: DRY: extract common logic vào shared utility/service/base class. KISS: không tạo abstract factory, strategy pattern, builder pattern trừ khi DD yêu cầu hoặc có ≥3 use case tương tự. YAGNI: không code cho future requirement chưa có. | MUST | Coding-rules.md (old) §10; practical viability | Code review: no unnecessary pattern; duplication < 5% |
| PHASE-CODE-13 | **Không Sửa RD/BD/DD Để Hợp Thức Hóa Code Sai**: Nếu code implementation phát hiện conflict với DD/RD/BD → dừng, tạo Q&A/Impact Analysis/CR → re-approve upstream → mới sửa code match. Không "adjust" design doc để match wrong code. | MUST | Change-management-rules.md; project-rules.md GLOBAL-PROJ-06 | Conflict → Q&A/CR exists; upstream re-approved before code fix |
| PHASE-CODE-14 | **Traceability Code ↔ DD ↔ Test**: Mỗi class/method có trace comment hoặc annotation: `// DD: DD-D01-FN-01`, `// AC: AC-D01-01`. Test method name: `should_<expectedBehavior>_when_<condition>` trace AC ID. Traceability matrix cập nhật Code column. | MUST | Sdlc-rules.md §3; traceability-matrix-template.md | Code: trace comment present; test naming convention; matrix updated |
| PHASE-CODE-15 | **Security Coding Practice**: Input validation (DTO @Valid + service), Output encoding (Thymeleaf/React auto-escape), SQL injection (JPA param binding), No secret in log, Password BCrypt cost=12, JWT HS256 30min, CORS/CSP per config, Rate limit (Bucket4j/Resilience4j), Dependency scan pass. | MUST | Security-rules.md; coding-standard-template.md §6 | Security checklist: all 10 practices implemented |
| PHASE-CODE-16 | **Code Review Gate**: Self-review (checklist) → Peer/AI Review per `phases/review-rules.md` → Fix → Re-review → Human Approve. Review kiểm tra: matches DD, domain/stack/policy, Flyway valid, no secret/real data, traceability, relevant checks have evidence. Unit test trong Code phase allowed. | MUST | Quality-gates.md#code; review-rules.md | Review report PASS; Human Approval record |

---

## Exceptions

| Exception ID | Rule ID | Lý do | Phạm vi | Thời hạn | Approver / Ngày | Status |
|---|---|---|---|---|---|---|
| (none) | — | — | — | — | — | — |

---

## Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-PHASE-CODE v1.0 / Draft 2026-12-06 | **APPROVE RULES FOR REVIEW** | minhquyen3031994 | 2026-12-06 14:30 UTC+7 | Approved for AI Review with 15 other rule files |

> **Versioning per** `change-management-rules.md` GLOBAL-CM-10: Version chỉ tăng khi có Human Approve. AI Review PASS ≠ version bump.