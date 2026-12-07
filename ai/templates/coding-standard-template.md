# Coding Standard Template — {{Title}}

| Metadata | Giá trị |
| --- | --- |
| Document ID | {{Document ID}} |
| Version | {{Version}} |
| Status | Draft |
| Related Documents | {{DD ID, Architecture, Tech Stack, version và approval evidence}} |
| Domain / Scope | {{Backend / Frontend / Shared / Full Stack}} |
| Owner / Updated | {{Người phụ trách / thời điểm + múi giờ}} |

> Template v1 — Pending Human Approval. Sao chép sang `docs/coding-standards/`; thay metadata/placeholder; không ghi đè template. N/A cần lý do. Thiếu thông tin ghi Pending/Q&A. Template này **không** phê duyệt tài liệu sinh ra.

Áp dụng [Coding Rules](../rules/coding-rules.md), [Security Rules](../rules/security-rules.md), [Testing Rules](../rules/testing-rules.md), [Database Rules](../rules/database-rules.md), [Project Rules](../rules/global/project-rules.md §GLOBAL-PROJ-06,08,09,10), [Review Rules](../rules/phases/review-rules.md §PHASE-REVIEW-05,07,08,10), [AI Governance Rules](../rules/global/ai-governance-rules.md §GLOBAL-AI-06,07), [Architecture](../context/architecture.md), [Tech Stack](../context/tech-stack.md), [DD Template](dd-template.md) và [Traceability Matrix](traceability-matrix-template.md).

---

## 1. Language Standards

### 1.1 Backend — Java 21 + Spring Boot 3.5.x
| Standard | Rule | Tool / Enforcement |
| --- | --- | --- |
| **Language Version** | Java 21 (LTS), preview features disabled | `java.version=21` in pom.xml |
| **Framework** | Spring Boot 3.5.x, Spring Framework 6.1.x | BOM managed |
| **Build Tool** | Maven 3.9+ | `mvnw` wrapper |
| **Code Style** | Google Java Style + project customizations | Spotless + Checkstyle |
| **Static Analysis** | SpotBugs, PMD, Error Prone | Maven plugins |
| **Dependencies** | No SNAPSHOT in release; license check | OWASP Dependency Check |
| **Formatting** | 4 spaces indent, 120 char line limit, trailing comma | Spotless (google-java-format) |
| **Imports** | No wildcard imports; static imports only for assertions | Checkstyle |

### 1.2 Frontend — TypeScript 5.9 + React 19.3 + Vite 8.4
| Standard | Rule | Tool / Enforcement |
| --- | --- | --- |
| **Language Version** | TypeScript 5.9.x (strict mode) | `tsconfig.json` |
| **Framework** | React 19.3.x (functional components + hooks only) | ESLint react-hooks |
| **Build Tool** | Vite 8.4.x | `vite.config.ts` |
| **Code Style** | Airbnb TypeScript Style + Prettier | ESLint + Prettier |
| **Static Analysis** | ESLint (typescript-eslint, react, jsx-a11y) | `npm run lint` |
| **Formatting** | 2 spaces indent, 100 char line limit, semi-colons, single quotes | Prettier |
| **Module System** | ES Modules only; path aliases configured | Vite resolve.alias |

### 1.3 Shared — Database & API
| Standard | Rule |
| --- | --- |
| **SQL Dialect** | PostgreSQL 17 syntax |
| **Migration** | Flyway versioned + repeatable (see migration-template.md) |
| **API Spec** | OpenAPI 3.0.3 YAML (see openapi-template.md) |
| **Naming (DB)** | snake_case tables/columns, PK=`id` (UUID), FK=`{table}_id` |
| **Naming (API)** | camelCase JSON, kebab-case paths, PascalCase schemas |

---

## 2. Architecture Patterns

### 2.1 Modular Monolith Structure
```
backend/
├── modules/
│   ├── auth/           # D01 - Authentication & Authorization
│   ├── employee/       # D02 - Employee Management
│   ├── organization/   # D03 - Organization Management
│   ├── leave/          # D04 - Leave Management
│   └── workflow/       # D05 - Workflow Management
├── shared/
│   ├── kernel/         # Shared kernel: Result, Error, Events, Utilities
│   ├── security/       # JWT, Permission evaluation, Audit
│   └── infrastructure/ # Database config, Flyway, Observability
└── bootstrap/          # Application entry, wiring
```

### 2.2 Domain-Driven Design (Lite) per Module
```
modules/{domain}/
├── api/                # REST Controllers, DTOs (OpenAPI mapped)
├── application/        # Use Cases / Services (orchestration)
├── domain/             # Entities, Value Objects, Domain Events, Repository Interfaces
├── infrastructure/     # Repository Impl, External Clients, Mappers
└── config/             # Spring @Configuration for this module
```

### 2.3 Layer Responsibilities
| Layer | Responsibility | Allowed Dependencies |
| --- | --- | --- |
| **api** | HTTP mapping, validation, serialization | application, shared.kernel |
| **application** | Transaction boundary, orchestration, domain logic coordination | domain, shared.kernel, infrastructure (via interfaces) |
| **domain** | Pure business logic, invariants, rules | shared.kernel only (no Spring, no DB) |
| **infrastructure** | JPA/Hibernate, SQL, External APIs, File storage | domain (implements interfaces), shared.kernel |

> **Rule**: Domain layer **không** phụ thuộc Spring, JPA, hoặc thư viện infrastructure. Dùng interface/repository pattern.

---

## 3. Naming Conventions

### 3.1 Backend (Java)
| Element | Convention | Example |
| --- | --- | --- |
| Package | `com.hrm.{domain}.{layer}` | `com.hrm.employee.application` |
| Class (Entity) | PascalCase, noun | `Employee`, `LeaveRequest` |
| Class (Value Object) | PascalCase, noun | `EmployeeCode`, `LeaveBalance` |
| Class (Repository Interface) | `{Entity}Repository` | `EmployeeRepository` |
| Class (Repository Impl) | `{Entity}JpaRepository` / `{Entity}R2dbcRepository` | `EmployeeJpaRepository` |
| Class (Service/UseCase) | `{Action}{Entity}UseCase` / `{Entity}Service` | `CreateEmployeeUseCase`, `LeaveService` |
| Class (Controller) | `{Entity}Controller` | `EmployeeController` |
| Class (DTO Request) | `{Action}{Entity}Request` | `CreateEmployeeRequest` |
| Class (DTO Response) | `{Entity}Response` / `{Action}{Entity}Response` | `EmployeeResponse`, `LoginResponse` |
| Class (Mapper) | `{Entity}Mapper` | `EmployeeMapper` |
| Class (Exception) | `{BusinessMeaning}Exception` | `InsufficientLeaveBalanceException` |
| Method | camelCase, verb phrase | `findById`, `calculateBalance` |
| Field/Variable | camelCase, noun | `employeeId`, `hireDate` |
| Constant | UPPER_SNAKE_CASE | `MAX_LEAVE_DAYS` |
| Enum | PascalCase, values UPPER_SNAKE_CASE | `EmploymentType.FULL_TIME` |
| Test Class | `{ClassUnderTest}Test` | `EmployeeServiceTest` |
| Test Method | `should{ExpectedBehavior}When{Condition}` | `shouldReturnEmployeeWhenExists` |

### 3.2 Frontend (TypeScript/React)
| Element | Convention | Example |
| --- | --- | --- |
| File/Folder | kebab-case | `employee-list.tsx`, `use-employee.ts` |
| Component | PascalCase | `EmployeeList`, `LeaveRequestForm` |
| Hook | `use` + PascalCase | `useEmployee`, `useLeaveBalance` |
| Function | camelCase, verb | `fetchEmployees`, `formatDate` |
| Variable | camelCase, noun | `employeeList`, `isLoading` |
| Constant | UPPER_SNAKE_CASE | `API_BASE_URL`, `MAX_FILE_SIZE` |
| Type/Interface | PascalCase, `Type` suffix optional | `Employee`, `EmployeeResponse`, `CreateEmployeeRequest` |
| Enum | PascalCase, values UPPER_SNAKE_CASE | `LeaveStatus.APPROVED` |
| CSS/Style | CSS Modules `.module.css` or Tailwind | `employee-list.module.css` |
| Test File | `{name}.test.tsx` / `{name}.spec.ts` | `employee-list.test.tsx` |

### 3.3 Database (PostgreSQL)
| Element | Convention | Example |
| --- | --- | --- |
| Table | snake_case, plural | `employees`, `leave_requests` |
| Column | snake_case | `employee_id`, `hire_date`, `is_active` |
| Primary Key | `id` (UUID) | `id UUID PRIMARY KEY` |
| Foreign Key | `{ref_table}_id` | `department_id`, `manager_employee_id` |
| Index | `idx_{table}_{columns}` | `idx_employees_department_id` |
| Unique Constraint | `uk_{table}_{columns}` | `uk_employees_employee_code` |
| Check Constraint | `ck_{table}_{condition}` | `ck_leave_balance_remaining_positive` |
| Sequence | `{table}_{column}_seq` | (không dùng sequence, dùng UUID) |
| View | `v_{purpose}` | `v_employee_with_dept` |
| Function | `fn_{purpose}` | `fn_calculate_leave_days` |

### 3.4 API (OpenAPI/REST)
| Element | Convention | Example |
| --- | --- | --- |
| Base Path | `/api/v1` | `/api/v1/employees` |
| Resource Path | kebab-case, plural | `/api/v1/leave-requests` |
| Path Param | `{resourceId}` camelCase | `{employeeId}`, `{leaveRequestId}` |
| Query Param | camelCase | `page`, `pageSize`, `filterStatus`, `sortBy` |
| Request/Response JSON | camelCase | `employeeId`, `hireDate`, `isActive` |
| Schema (OpenAPI) | PascalCase | `EmployeeResponse`, `CreateEmployeeRequest` |
| Error Type URI | `https://api.hrm.com/errors/{kebab-case}` | `https://api.hrm.com/errors/validation-failed` |

---

## 4. Error Handling

### 4.1 Backend Exception Hierarchy
```java
// Shared kernel
public sealed interface DomainError permits BusinessError, ValidationError, NotFoundError, ConflictError, AuthorizationError, SystemError {}

// Application layer throws DomainError
// Global @ControllerAdvice maps to ProblemDetails (RFC 7807)
```

| Exception Type | HTTP Status | When to Use |
| --- | --- | --- |
| `ValidationError` | 400 | Request validation failed (body, params, headers) |
| `UnauthorizedError` | 401 | JWT missing, invalid, expired |
| `AuthorizationError` | 403 | Authenticated but insufficient permission/scope |
| `NotFoundError` | 404 | Resource not found |
| `ConflictError` | 409 | Duplicate, version mismatch, business rule violation |
| `BusinessError` | 422 | Valid request but business rule prevents completion |
| `RateLimitError` | 429 | Too many requests |
| `SystemError` | 500 | Unexpected (log with traceId, don't expose details) |

### 4.2 Frontend Error Handling
```typescript
// API client intercepts ProblemDetails response
// Custom hook: useApiError() returns standardized error object
// Toast/Notification for user-facing errors
// Silent retry for 429/5xx with exponential backoff
```

---

## 5. Logging & Observability

### 5.1 Structured Logging (JSON)
```java
// SLF4J + Logback + Logstash encoder
// Every log entry: timestamp, level, traceId, spanId, logger, message, fields
// MDC: traceId, spanId, userId, employeeId, requestId
```

| Level | Use Case | Sampling |
| --- | --- | --- |
| `ERROR` | System errors, unhandled exceptions, failed business operations | 100% |
| `WARN` | Recoverable issues, deprecated API usage, slow queries | 100% |
| `INFO` | Business events (login, approve, create), request/response summary | 100% |
| `DEBUG` | Detailed flow, SQL parameters, external API calls | Dev/Staging only |
| `TRACE` | Very verbose, loop iterations, large payloads | Off in Prod |

### 5.2 Key Log Events (Audit + Business)
| Event | Fields |
| --- | --- |
| `LOGIN_SUCCESS` | `traceId, accountId, email, role, ip` |
| `LOGIN_FAILED` | `traceId, email, reason, ip` |
| `LOGOUT` | `traceId, accountId` |
| `PERMISSION_DENIED` | `traceId, accountId, resource, action, scope` |
| `ENTITY_CREATED` | `traceId, entityType, entityId, actorId` |
| `ENTITY_UPDATED` | `traceId, entityType, entityId, actorId, changedFields` |
| `ENTITY_DELETED` | `traceId, entityType, entityId, actorId` |
| `WORKFLOW_STARTED` | `traceId, instanceId, definitionId, requesterId` |
| `WORKFLOW_APPROVED` | `traceId, instanceId, step, approverId` |
| `WORKFLOW_REJECTED` | `traceId, instanceId, step, approverId, reason` |

### 5.3 Metrics (Micrometer + Prometheus)
| Metric | Type | Labels |
| --- | --- | --- |
| `http.server.requests` | Timer | `method, uri, status, outcome` |
| `db.query.duration` | Timer | `operation, table, outcome` |
| `business.operation.duration` | Timer | `operation, domain, outcome` |
| `jwt.validation` | Counter | `outcome` (success/expired/invalid) |
| `permission.check` | Counter | `resource, action, role, outcome` |

---

## 6. Security Practices

| Practice | Rule |
| --- | --- |
| **Input Validation** | Validate at API boundary (Jakarta Validation + custom), never trust client |
| **Output Encoding** | JSON serialization auto-encodes; no HTML/JS in API responses |
| **SQL Injection** | JPA/Hibernate parameter binding only; no string concatenation in native queries |
| **Secrets** | Never in code/config; use `.env` (local), Secrets Manager (AWS), Spring `@Value("${secret}")` |
| **Password** | BCrypt cost=12 (D01), never log, never return in API |
| **JWT** | HS256, 30min TTL, token_version invalidation, no refresh token |
| **CORS** | Allowlist only (no `*`), credentials true only for allowlist origins |
| **CSP** | Restrictive: `default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'` |
| **Rate Limiting** | Per endpoint: auth stricter (5/15min), API moderate (100/min), static loose |
| **Dependency Scanning** | OWASP Dependency Check in CI, fail on CVSS ≥ 7 |

---

## 7. Testing Standards

### 7.1 Test Pyramid
| Level | Target Coverage | Tools | Location |
| --- | --- | --- | --- |
| **Unit** | ≥ 80% (domain/application) | JUnit 5, Mockito, AssertJ | `src/test/java` |
| **Integration** | ≥ 70% (repository, controller, external client) | SpringBootTest, Testcontainers, WireMock | `src/test/java` |
| **Contract** | 100% OpenAPI endpoints | Spring Cloud Contract / Pact | `src/test/resources/contracts` |
| **E2E** | Critical paths only | Playwright / Cypress | `frontend/e2e/` |

### 7.2 Test Naming & Structure
```java
// Unit: Given-When-Then in method name
@Test
void shouldReturnEmployeeWhenExists() { ... }

@Test
void shouldThrowNotFoundWhenEmployeeNotExists() { ... }

// Integration: @SpringBootTest + @Transactional (rollback)
@SpringBootTest
@Testcontainers
class EmployeeRepositoryTest { ... }

// Test Data Builders (Builder pattern)
EmployeeTestBuilder.anEmployee()
    .withEmployeeCode("EMP001")
    .withDepartment(department)
    .build();
```

### 7.3 Test Data Rules
- **Synthetic only**: No real names, emails, IDs
- **Isolated**: Each test creates own data; `@Transactional` rollback
- **Builders**: Use test data builders for complex objects
- **Fixtures**: JSON fixtures for contract/API tests only

---

## 8. Git Commit Format

```
<type>(<scope>): <subject>

<body>

<footer>
```

| Type | Description |
| --- | --- |
| `feat` | New feature |
| `fix` | Bug fix |
| `refactor` | Code restructure without behavior change |
| `perf` | Performance improvement |
| `test` | Add/update tests |
| `docs` | Documentation only |
| `chore` | Build, config, deps, maintenance |
| `security` | Security fix |
| `migration` | Flyway migration |

| Scope | Example |
| --- | --- |
| Domain | `auth`, `employee`, `organization`, `leave`, `workflow` |
| Layer | `api`, `application`, `domain`, `infrastructure` |
| Cross-cutting | `security`, `observability`, `database`, `config` |

**Examples:**
```
feat(employee): add employee search by department

Implements REQ-D02-08. Adds query method to EmployeeRepository
and endpoint GET /api/v1/employees?departmentId={id}.

Closes #123
```

```
fix(auth): handle unknown email in brute-force counter

Resolves QA-D01-23. Unknown emails now tracked separately
without locking real accounts.

Related to CR-045
```

---

## 9. Code Review Checklist

| Category | Checks |
| --- | --- |
| **Correctness** | Requirements met, edge cases handled, business rules enforced |
| **Architecture** | Layer boundaries respected, no circular deps, DDD patterns followed |
| **Security** | Input validation, authz check, no secrets, proper error messages |
| **Performance** | N+1 queries avoided, indexes exist, pagination used, caching appropriate |
| **Testing** | Unit tests for logic, integration for repos/controllers, contract for API |
| **Observability** | Structured logs with traceId, metrics emitted, audit events logged |
| **Documentation** | JavaDoc for public APIs, README updated, OpenAPI spec in sync |
| **Dependencies** | No unnecessary deps, licenses compatible, vulnerabilities scanned |
| **Database** | Migration follows patterns, backward compatible, rollback plan documented |

---

## 10. Traceability to DD

| DD ID | Coding Standard Section | Enforcement |
| --- | --- | --- |
| {{DD-xx}} | {{Section #}} | {{Static analysis / Code review / Test}} |

---

## 11. Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
| --- | --- | --- | --- | --- |
| {{Link hoặc Pending}} | Pending | {{Cần chỉ định}} | {{Pending}} | {{Pending}} |

> Chỉ ghi Approve / Request changes / Reject khi có quyết định thực tế đúng phiên bản. Template hoặc AI Review PASS **không** phê duyệt tài liệu sinh ra.