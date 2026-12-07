# Design Principles — HRM

| Metadata | Giá trị |
|---|---|
| Document ID | CTX-DESIGN-PRINCIPLES |
| Version | 1.0 |
| Status | **Approved — In AI Review** |
| Related Documents | `ai/context/architecture.md`, `ai/context/business-context.md`, `ai/rules/global/architecture-rules.md`, `ai/rules/phases/bd-rules.md`, `ai/rules/phases/dd-rules.md`, `ai/rules/global/project-rules.md` |

---

## 1. Nguyên tắc cốt lõi

### 1.1 Business-First Design
- **Nghiệp vụ dẫn dắt kỹ thuật**: Mọi thiết kế bắt đầu từ business problem → business rule → functional requirement → technical design.
- RD/BD viết cho business audience (Khách hàng, PO, BrSE) trước, technical audience (SE, Dev, Tester) sau.
- Không bắt đầu từ API, DB schema, class design — đó là việc BD/DD.

### 1.2 Spec-Driven Development
- Artifact upstream (Requirement → Q&A → RD → BD → DD) là **specification**.
- Code **phải match spec** — không "code first, doc later" cho business logic.
- Traceability 2 chiều bắt buộc: Code ↔ DD ↔ BD ↔ RD ↔ Requirement.

### 1.3 Phase Separation (Ranh giới công đoạn)

| Phase | Trách nhiệm | KHÔNG làm |
|---|---|---|
| **Requirement/Q&A** | Phân tích nhu cầu, phân loại, phát hiện thiếu/mâu thuẫn, tạo Q&A | Class/method, API schema, SQL, physical DB, validation logic, error code, transaction, concurrency, frontend component, security config |
| **RD** | Use case detail, BR, AC, NFR, Data req (logical), AuthZ req, State def, Error scenario | Class/method, API schema chi tiết, SQL/DDL, physical DB, validation regex, error code mapping, transaction isolation, concurrency, sequence diagram, frontend component, security config detail |
| **BD** | Function-driven: function org, screen, flow, BR/validation/permission/exception, logical data, API overview, AuthZ design, NFR mapping | Class/method design, annotation, full physical schema, API contract hoàn chỉnh, algorithm implement, validation logic chi tiết, error code mapping đầy đủ, transaction boundary, isolation level, concurrency control, sequence diagram chi tiết, security config chi tiết |
| **DD** | Implementation-ready: component responsibility, method logic, OpenAPI contract, physical schema, Flyway migration, transaction, concurrency, frontend component, validation, security, logging, test seams | Thay đổi business meaning, role, permission, state, calculation, retention, exception outcome đã approve ở RD/BD |

### 1.4 Domain-Driven Modular Monolith
- Module = Domain nghiệp vụ (D01–D05) tại package `com.hrm.{domain}`.
- Domain ownership: business logic + data của domain đó.
- Cross-domain qua **published interfaces** (service interface, DTO, event) — KHÔNG truy cập repository/table trực tiếp.
- Shared kernel chỉ technical utilities (`platform/`).

### 1.5 Security by Design
- Backend chịu trách nhiệm bảo vệ nghiệp vụ: AuthZ (RBAC + Data Scope), Validation, BR enforcement, Transaction, Concurrency.
- Frontend chỉ UX, không phải security gate.
- Default Deny: không liệt kê = DENY.
- No secret in code/log/artifact.

### 1.6 Practical Viability over Enterprise Over-Engineering
- Mức độ: "foundation-standard with practical viability" (demo chất lượng nhưng đủ thực tế).
- Không abstract factory, strategy pattern, builder pattern trừ khi DD yêu cầu hoặc ≥3 use case tương tự (YAGNI).
- DRY: extract common logic khi ≥2 use case. KISS: ưu tiên đơn giản.

---

## 2. Nguyên tắc thiết kế chi tiết

### 2.1 API Design
- REST + OpenAPI 3.0.3, JSON, Bearer JWT.
- Resource-oriented URL, plural nouns.
- Standard HTTP status: 200, 201, 400, 401, 403, 404, 409, 422, 429, 500.
- Error response: RFC 7807 ProblemDetails.
- Traceability: `x-hrm-traceability` object trên operation.

### 2.2 Data Design
- Logical (RD/BD): Entity, attribute, type, PK/FK/UK, ownership.
- Physical (DD): Column length, precision, index, partition, CHECK constraint.
- Soft delete preferred. Audit columns trên mọi business table.
- Enum as CHECK constraint hoặc lookup table.

### 2.3 Transaction & Concurrency
- @Transactional ở Service method. Isolation: READ_COMMITTED default, SERIALIZABLE khi cần.
- Optimistic lock (@Version) cho entity hay conflict. Pessimistic lock (SELECT FOR UPDATE) cho critical section.
- Retry policy: max attempts, backoff, retryable exception. Deadlock prevention: lock ordering.

### 2.4 Error Handling
- Exception hierarchy: BaseException → BusinessException (4xx), SystemException (5xx), ValidationException (400), AuthorizationException (403), NotFoundException (404), ConflictException (409).
- Structured JSON log: timestamp, level, traceId, spanId, logger, message, context.
- Key events: request in/out, authZ decision, BR eval, exception, DB slow query.

### 2.5 Frontend Design
- React 19 + TypeScript 5.9 + Vite 8.4 + MUI.
- Component: function component + hooks. State: local (useState/useReducer), global (Context/Zustand/Redux Toolkit — per decision).
- API: typed client (generated from OpenAPI), error handling, loading state.
- No hardcode secret/URL. Token in memory only.

---

## 3. Quality Attributes (NFR Mapping)

| NFR Category | Design Approach |
|---|---|
| **Performance** | Pagination, indexing, caching (Redis — per decision), async processing, connection pooling |
| **Scalability** | Stateless backend, horizontal scaling (Fargate), read replica (future) |
| **Availability** | Health endpoint, graceful degradation, circuit breaker (Resilience4j) |
| **Security** | JWT HS256 30min, BCrypt cost=12, RBAC+Data Scope, rate limit, audit log, dependency scan |
| **Maintainability** | Modular monolith, domain boundaries, coding standard, traceability, test seams |
| **Observability** | Structured JSON log, metrics (latency, error rate, throughput), trace ID propagation |

---

## 4. Decision Log References

| Decision ID | Topic | Status |
|---|---|---|
| DEC-020 | Modular Monolith Architecture | Approved |
| DEC-021 | Domain Boundaries (D01–D05) | Approved |
| DEC-022 | REST + OpenAPI 3.0 | Approved |
| DEC-023 | JWT HS256 30min, no refresh | Approved |
| DEC-024 | RBAC + Data Scope (Admin/Manager/Employee) | Approved |
| DEC-025 | Flyway Migration Only | Approved |
| DEC-026 | Soft Delete Preferred | Approved |
| DEC-027 | Practical Viability Level | Approved |

---

## Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-CTX-DESIGN-PRINCIPLES v1.0 / Draft 2026-12-06 | **APPROVE FOR AI REVIEW** | minhquyen3031994 | 2026-12-06 16:15 UTC+7 | Created per fix plan; approved for AI Review |