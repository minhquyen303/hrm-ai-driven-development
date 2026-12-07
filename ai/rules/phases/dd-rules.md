# DD Rules — HRM

| Metadata | Giá trị |
|---|---|
| Document ID | PHASE-DD |
| Version | 1.1 |
| Status | **Approved — In AI Review** |
| Related Documents | `ai/rules/README.md`, `ai/rules/phases/bd-rules.md`, `ai/rules/phases/coding-rules.md`, `ai/rules/phases/testing-rules.md`, `ai/rules/global/architecture-rules.md`, `ai/rules/global/security-rules.md`, `ai/rules/global/database-rules.md` (to be created), `ai/templates/dd-template.md`, `ai/templates/openapi-template.md`, `ai/templates/migration-template.md`, `ai/templates/coding-standard-template.md`, `ai/quality-gates.md#dd` |

---

## Mục đích

Định nghĩa quy tắc cho **Detailed Design (DD)** — thiết kế chi tiết implementation-ready: component responsibility, logic detail, API contract (OpenAPI), database schema, Flyway migration, transaction, concurrency, frontend design, validation/security/logging/error handling, traceability.

---

## Rules

| Rule ID | Rule | Level | Reason | Verification Method |
|---|---|---|---|---|
| PHASE-DD-01 | **DD dựa trên RD + BD đã Human Approve**: Không tạo DD từ BD chưa PASS + Human Approve. BD version chính xác ghi trong DD frontmatter. RD version cũng tham chiếu. | MUST | SDLC gate; quality-gates.md#dd | DD frontmatter: upstream BD/RD ID, version, approval evidence |
| PHASE-DD-02 | **Component Responsibility**: Mỗi component (Controller, Service, Repository, Entity, DTO, Mapper, Exception, Config, Frontend Component, Hook, API Client) có: Component ID (`DD-D{domain}-{layer}-{nn}`), Responsibility (single sentence), Public Interface (method signature), Dependencies (injected components), BD Function ID trace. | MUST | Implementability; dd-template.md §2 | Component table: ID, responsibility, interface, deps, BD trace |
| PHASE-DD-03 | **Detailed Logic per Method**: Mỗi public method có: Method signature, Preconditions, Step-by-step logic (numbered, với branching condition), Postconditions, Exception scenarios (condition, exception type, handling), Transaction boundary (@Transactional scope), Concurrency control (optimistic lock version, pessimistic lock, retry policy). | MUST | dd-template.md §3; implementability | Method spec: all 7 elements present per public method |
| PHASE-DD-04 | **API Contract — OpenAPI 3.0.3**: Mọi endpoint định nghĩa tại `docs/api/` theo `ai/templates/openapi-template.md`: operationId, summary, description, parameters, requestBody, responses (200, 400, 401, 403, 404, 409, 422, 429, 500), security (BearerAuth), **x-hrm-traceability** object: `{ bdFunctionId: string, ddId: string, acIds: string[], nfrIds: string[], scopeInterface?: boolean }`. **DD refine BD interface contract (API Overview)** — thêm technical detail: validation, exact error codes, security schema, **KHÔNG thay đổi business meaning** (endpoint, logical fields, authZ intent). Schema components: type, format, constraints, example, enum, nullable, readOnly/writeOnly, deprecated. | MUST | openapi-template.md; dd-template.md §4; spec-driven; FIND-RULES-003, 004, 005 resolution | OpenAPI spec valid; x-hrm-traceability object present with all fields; scopeInterface flag for cross-domain scope endpoints; all endpoints covered |
| PHASE-DD-05 | **Database Design — Physical Schema**: Mỗi table: Table name (snake_case), Column (name, type, length, precision, scale, nullable, default, auto-increment), PK, FK (ref table, column, on delete/update), Index (name, columns, unique), Check constraint, Partition (nếu có). Domain-owned tables only. Cross-domain FK read-only. | MUST | dd-template.md §5; migration-template.md; architecture-rules.md | Schema doc: all physical details; owner domain clear |
| PHASE-DD-06 | **Flyway Migration**: Mọi schema change có migration file: `V{version}__{description}.sql` (versioned) hoặc `R__{description}.sql` (repeatable). Per-domain folder (`db/migration/d01/`...). Migration metadata: DD Reference, Impact Analysis ID, Type (DDL/DML), Compatibility (Backward/Forward), Lock level, Downtime estimate, Rollback script, Test plan. Tuân thủ `ai/templates/migration-template.md`. | MUST | migration-template.md; database-rules.md; architecture-rules.md | Migration file exists per schema change; metadata complete |
| PHASE-DD-07 | **Transaction & Rollback**: Xác định transaction boundary per use case: @Transactional scope (class/method), Isolation level (READ_COMMITTED default, SERIALIZABLE khi cần), Read-only optimization, Rollback conditions (exception type, business rule violation), Savepoint usage (nested transaction), Timeout. | MUST | dd-template.md §6; coding-rules.md | Transaction spec per UC: boundary, isolation, rollback, timeout |
| PHASE-DD-08 | **Concurrency Control**: Optimistic lock (version column, @Version) cho entity hay conflict. Pessimistic lock (SELECT FOR UPDATE) cho critical section. Retry policy (max attempts, backoff, retryable exception). Deadlock prevention (lock ordering). | MUST | dd-template.md §7; coding-rules.md | Concurrency spec: strategy per entity/operation |
| PHASE-DD-09 | **Frontend Component Design**: Mỗi component: Component ID, Props interface, State (local, global via context/store), Events (emit/handle), API Integration (endpoint, request/response type, error handling), Lifecycle (mount, update, unmount), Accessibility (ARIA), Responsive behavior. Screen wireframe từ BD refine thành component tree. | MUST | dd-template.md §8; coding-standard-template.md | Component spec: all 8 elements; component tree matches BD screen |
| PHASE-DD-10 | **Validation Rules**: Bean Validation annotations trên DTO (@NotNull, @Size, @Pattern, @Email, @Past/@Future, custom @Valid). Custom validator class cho business rule phức tạp. Validation groups (Default, Create, Update). Error message key (i18n ready). Frontend validation mirror (Zod/Yup schema) — same rules. | MUST | dd-template.md §9; coding-standard-template.md; security-rules.md | DTO: annotations present; custom validator implemented; frontend schema matches |
| PHASE-DD-11 | **Security Design**: Input validation (DTO + service), Output encoding (XSS prevention), SQL injection prevention (JPA param binding), CSRF (Spring Security default, stateless JWT less relevant but kept), CORS (allowlist from config), CSP (directives per config), Rate limiting (per endpoint/IP), Audit logging (structured, no secret), Secret injection (env/Secrets Manager). | MUST | security-rules.md; dd-template.md §10; architecture-rules.md | Security config: all 9 controls implemented; config externalized |
| PHASE-DD-12 | **Logging & Error Handling**: Structured JSON log (timestamp, level, traceId, spanId, logger, message, context). Key events: request in/out, authZ decision, business rule eval, exception, DB slow query. Exception hierarchy: BaseException → BusinessException (4xx), SystemException (5xx), ValidationException (400), AuthorizationException (403), NotFoundException (404), ConflictException (409). Error response: RFC 7807 ProblemDetails. | MUST | dd-template.md §11; coding-standard-template.md; openapi-template.md | Log format JSON; exception hierarchy implemented; ProblemDetails response |
| PHASE-DD-13 | **Data Mapping**: DTO ↔ Entity mapping (MapStruct hoặc manual), Request DTO → Domain Object → Entity → Response DTO. Mapping rules: nullable handling, enum conversion, date format (ISO 8601 UTC), collection mapping. | MUST | dd-template.md §12; coding-standard-template.md | Mapping code: MapStruct interface or manual mapper; rules documented |
| PHASE-DD-14 | **Test Seams**: Interface cho mock/stub: Repository interface, External API client interface, Domain service interface, Time provider (Clock), Random/UUID provider. Để unit test isolated. | MUST | dd-template.md §13; testing-rules.md; coding-rules.md | Interface exists for all external dependencies |
| PHASE-DD-15 | **Traceability to BD**: Mỗi DD element (component, method, API endpoint, table, migration, validation rule, security config) trace về BD Function ID, RD UC ID, AC ID, NFR ID. Matrix 11 cột cập nhật với DD/Code column. | MUST | review-rules.md PHASE-REVIEW-10; documentation-rules.md GLOBAL-DOC-06; traceability-matrix-template.md | Traceability matrix: DD column populated; bidirectional check |
| PHASE-DD-16 | **No Business Change**: DD **KHÔNG** thay đổi business meaning, role, permission, state, calculation, retention, exception outcome đã duyệt ở RD/BD. Phát hiện conflict → Q&A + Impact Analysis → CR → re-approval RD/BD trước khi sửa DD. | MUST | change-management-rules.md; design-principles.md | DD review: no deviation from approved RD/BD |
| PHASE-DD-17 | **Coding Standard Compliance**: DD phải tuân thủ `ai/templates/coding-standard-template.md`: naming convention, package structure, formatting, error handling pattern, logging pattern, security practice, testing standard. DD review bao gồm coding standard check. | MUST | coding-standard-template.md; coding-rules.md | DD spec matches coding standard; automated check passes |
| PHASE-DD-18 | **DD Self-Check & Review Gate**: Creator self-check (all 17 rules) → Independent Reviewer review per `quality-gates.md#dd` checklist: Contract/validation/authorization/error/state/transaction/concurrency/schema precise, consistent, implementable without guessing. FAIL → fix revision → re-review. **Chỉ PASS + Human Approve exact revision cho phép Code**. | MUST | quality-gates.md#dd; review-rules.md | Self-check signed; review report PASS; Human Approval record |

---

## Exceptions

| Exception ID | Rule ID | Lý do | Phạm vi | Thời hạn | Approver / Ngày | Status |
|---|---|---|---|---|---|---|
| (none) | — | — | — | — | — | — |

---

## Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-PHASE-DD v1.0 / Draft 2026-12-06 | **APPROVE RULES FOR REVIEW** | minhquyen3031994 | 2026-12-06 14:30 UTC+7 | Approved for AI Review with 15 other rule files |
| REVIEW-PHASE-DD v1.1 / Fix FIND-RULES-003, 004, 005 | **FIX APPLIED** | AI Reviewer | 2026-12-06 16:20 UTC+7 | PHASE-DD-04: x-hrm-traceability object with scopeInterface; DD refine BD contract no business meaning change |

> **Versioning per** `change-management-rules.md` GLOBAL-CM-10: Version chỉ tăng khi có Human Approve. AI Review PASS ≠ version bump.