# Code Review Checklist — HRM

| Metadata | Giá trị |
|---|---|
| Document ID | CODE-REVIEW-CHECKLIST |
| Version | 1.0 |
| Status | **Approved for AI Review** |
| Related Documents | `ai/rules/phases/coding-rules.md`, `ai/rules/phases/testing-rules.md`, `ai/rules/global/security-rules.md`, `ai/rules/phases/review-rules.md`, `ai/quality-gates.md#code`, `ai/templates/coding-standard-template.md`, `ai/templates/dd-template.md`, `ai/templates/openapi-template.md`, `ai/templates/test-case-template.md`, `ai/checklists/common-review-checklist.md` |

---

## Mục đích

Checklist cho **Code Review Gate**. Dùng cho `implement-code` và `review-code` skills. Kiểm tra source code, migration, unit tests trước Test gate.

Reviewer đánh giá từng item: **PASS / FAIL / NEED_HUMAN / N/A**.

**Phân biệt**:
- **Static Review**: đọc và phân tích source code
- **Dynamic Verification**: chạy build, test hoặc kiểm tra thực tế (chỉ trong phạm vi Human approved)

---

## 22 Review Criteria

### 1. Correctness vs Approved Design
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CODE-01 | Correctness | Mọi DD Component ID có file/symbol corresponding (package, class, interface) | Backend, Frontend | `coding-rules.md`, `dd-template.md` §2 | Kiểm tra project structure ↔ DD §2 | Mapping 1:1 | CRITICAL |
| CODE-02 | Correctness | Method signatures match DD §3 (name, parameters, return type, exceptions) | Backend, Frontend | `coding-rules.md`, `dd-template.md` §3 | So khớp signature | Signatures match | CRITICAL |
| CODE-03 | Correctness | Service methods implement DD §3 logic exactly — no deviation | Backend | `coding-rules.md`, `dd-template.md` §3 | Đọc service logic vs DD | Logic identical | CRITICAL |
| CODE-04 | Correctness | OpenAPI ↔ Controller: endpoints, request/response schemas, status codes, security match | Backend | `coding-rules.md`, `openapi-template.md` | So khớp Controller vs OpenAPI | Contract match | CRITICAL |
| CODE-05 | Correctness | Frontend component props, state, events, API calls match DD §8 | Frontend | `coding-rules.md`, `dd-template.md` §8 | So khớp Component vs DD §8 | Component spec match | MAJOR |

### 2. Architecture & Domain Boundary
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CODE-06 | Architecture | Modular Monolith: domain isolation (d01-auth, d02-employee, d03-org, d04-leave, d05-workflow) | Backend, Frontend | `architecture-rules.md`, `coding-rules.md` | Kiểm tra package/module structure | Domain隔离, no cross-domain direct access | CRITICAL |
| CODE-07 | Architecture | Backend Layer Responsibility: Controller → Service → Repository (no skip) | Backend | `coding-rules.md` | Kiểm tra call chain | Layered architecture | MAJOR |
| CODE-08 | Architecture | Cross-domain via interface/contract only (no direct DB access) | Backend | `architecture-rules.md`, `dd-rules.md` PHASE-DD-13 | Kiểm tra cross-domain calls | Interface-based | CRITICAL |
| CODE-09 | Architecture | Shared kernel chỉ chứa: common types, exceptions, utilities (no business logic) | Backend | `architecture-rules.md` | Kiểm tra shared module | No business logic | MAJOR |

### 3. API Contract Consistency
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CODE-10 | API Contract | Request DTO validation annotations match DD §9 | Backend | `coding-rules.md`, `dd-template.md` §9 | Kiểm tra DTO annotations | Bean Validation match | MAJOR |
| CODE-11 | API Contract | Response structure matches OpenAPI schema (field names, types, nested objects) | Backend | `coding-rules.md`, `openapi-template.md` | So khớp response vs schema | Schema match | MAJOR |
| CODE-12 | API Contract | HTTP status codes per operation match OpenAPI | Backend | `coding-rules.md`, `openapi-template.md` | Kiểm tra @ResponseStatus / ResponseEntity | Status codes match | MAJOR |
| CODE-13 | API Contract | Security scheme (BearerAuth) enforced on all protected endpoints | Backend | `coding-rules.md`, `security-rules.md` | Kiểm tra @SecurityRequirement / config | Auth enforced | CRITICAL |

### 4. Database Schema & Flyway Migration
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CODE-14 | DB/Migration | Migration files match DD §5 physical schema (tables, columns, PK, FK, Index, Check, Partition) | Backend | `coding-rules.md`, `dd-template.md` §5, `migration-template.md` | So khớp migration vs DD schema | Schema match | CRITICAL |
| CODE-15 | DB/Migration | Migration metadata complete: DD Ref, IA ID, Type, Compat (BACKWARD), Lock, Downtime, Rollback, Test Plan | Backend | `database-rules.md`, `migration-template.md` | Kiểm tra migration file header | Metadata complete | CRITICAL |
| CODE-16 | DB/Migration | Per-domain folder: `db/migration/d{domain}/` | Backend | `database-rules.md` | Kiểm tra folder structure | Correct folder | MAJOR |
| CODE-17 | DB/Migration | No modification of applied migrations (check git history) | Backend | `database-rules.md` | Kiểm tra git log applied migrations | Applied immutable | CRITICAL |
| CODE-18 | DB/Migration | Naming convention: `V{version}__{description}.sql`, snake_case | Backend | `database-rules.md` | Kiểm tra file naming | Convention followed | MAJOR |

### 5. Transaction & Data Integrity
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CODE-19 | Transaction | @Transactional boundary matches DD §6 (isolation, timeout, rollbackFor) | Backend | `coding-rules.md`, `dd-template.md` §6 | Kiểm tra @Transactional config | Config matches DD | CRITICAL |
| CODE-20 | Transaction | No business logic outside transaction boundary (where required) | Backend | `coding-rules.md`, `dd-template.md` §6 | Kiểm tra service methods | Logic in transaction | MAJOR |
| CODE-21 | Concurrency | Optimistic locking: @Version field trên entity (where DD specifies) | Backend | `coding-rules.md`, `dd-template.md` §7 | Kiểm tra entity @Version | Version field present | MAJOR |
| CODE-22 | Concurrency | Pessimistic locking: LockModeType / SELECT FOR UPDATE (where DD specifies) | Backend | `coding-rules.md`, `dd-template.md` §7 | Kiểm tra repository lock methods | Lock used correctly | MAJOR |
| CODE-23 | Integrity | FK constraints enforced at DB level (not only app level) | Backend | `database-rules.md` | Kiểm tra migration FK | FK in DB | MAJOR |

### 6. Input Validation
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CODE-24 | Validation | Bean Validation annotations on all request DTOs (NotNull, Size, Pattern, Email, Enum) | Backend | `coding-rules.md`, `dd-template.md` §9 | Kiểm tra DTO annotations | Annotations present | MAJOR |
| CODE-25 | Validation | Custom validators implemented per DD §9 (logic, error code, message) | Backend | `coding-rules.md`, `dd-template.md` §9 | Kiểm tra validator classes | Custom validators work | MAJOR |
| CODE-26 | Validation | Validation Groups (Create, Update, Patch) used correctly | Backend | `coding-rules.md`, `dd-template.md` §9 | Kiểm tra @Validated group | Groups applied | MINOR |
| CODE-27 | Validation | Frontend mirror validation (Zod/Yup) in sync with backend | Frontend | `coding-rules.md`, `dd-template.md` §9 | So khớp FE/BE validation | Mirror in sync | MAJOR |

### 7. Authentication
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CODE-28 | AuthN | JWT HS256, 30min expiry, token_version for revocation | Backend | `security-rules.md`, `coding-rules.md` | Kiểm tra JWT config | Config matches spec | CRITICAL |
| CODE-29 | AuthN | BCrypt cost=12 for password hashing | Backend | `security-rules.md` | Kiểm tra PasswordEncoder config | BCrypt cost=12 | CRITICAL |
| CODE-30 | AuthN | Refresh token rotation, secure storage | Backend | `security-rules.md` | Kiểm tra refresh token logic | Rotation implemented | MAJOR |
| CODE-31 | AuthN | MFA support (TOTP) if in scope | Backend | `security-rules.md` | Kiểm tra MFA implementation | MFA if required | MAJOR |

### 8. Authorization & Data Scope
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CODE-32 | AuthZ | @PreAuthorize / SecurityService checks match DD §10 | Backend | `coding-rules.md`, `dd-template.md` §10 | Kiểm tra authZ annotations/calls | Checks match DD | CRITICAL |
| CODE-33 | AuthZ | Data Scope enforced: Admin=All, Manager=Managed, Employee=Self | Backend | `security-rules.md`, `dd-template.md` §10 | Kiểm tra query filters / service logic | Scope filters applied | CRITICAL |
| CODE-34 | AuthZ | Default Deny: no endpoint accessible without explicit authZ | Backend | `security-rules.md` | Kiểm tra security config | Default deny | CRITICAL |
| CODE-35 | AuthZ | Cross-domain scope interface implemented per DD | Backend | `coding-rules.md`, `dd-template.md` §10 | Kiểm tra cross-domain calls | Interface used | MAJOR |

### 9. Security Vulnerabilities
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CODE-36 | Security | No SQL Injection: parameterized queries, no string concatenation in SQL | Backend | `security-rules.md`, `coding-rules.md` | Kiểm tra repository/query code | Parameterized queries | CRITICAL |
| CODE-37 | Security | No XSS: output encoding, CSP headers | Backend, Frontend | `security-rules.md`, `coding-rules.md` | Kiểm tra response encoding | Encoding + CSP | CRITICAL |
| CODE-38 | Security | No CSRF: SameSite=Strict/Lax, CSRF token for state-changing | Backend, Frontend | `security-rules.md` | Kiểm tra CSRF config | CSRF protection | MAJOR |
| CODE-39 | Security | Rate limiting implemented per DD §10 | Backend | `security-rules.md`, `dd-template.md` §10 | Kiểm tra rate limiter config | Rate limit active | MAJOR |
| CODE-40 | Security | Audit logging: key events (authZ decision, business rule eval, exception, sensitive access) | Backend | `security-rules.md`, `dd-template.md` §11 | Kiểm tra log statements | Audit events logged | CRITICAL |
| CODE-41 | Security | No hardcoded secrets, passwords, API keys | All | `security-rules.md` | Grep patterns (password, secret, key, token) | No secrets | CRITICAL |
| CODE-42 | Security | No real employee data in code/test/fixtures | All | `security-rules.md`, `database-rules.md` | Scan PII patterns | Synthetic only | CRITICAL |
| CODE-43 | Security | Sensitive data not logged (password, token, PII) | All | `security-rules.md` | Kiểm tra log statements | No sensitive in logs | CRITICAL |

### 10. Error Handling
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CODE-44 | Error Handling | Exception hierarchy: Base → BusinessException, SystemException, ValidationException, AuthorizationException, NotFoundException, ConflictException | Backend | `coding-rules.md`, `dd-template.md` §11 | Kiểm tra exception classes | Hierarchy implemented | MAJOR |
| CODE-45 | Error Handling | @ExceptionHandler / @ControllerAdvice returns ProblemDetails (RFC 7807) | Backend | `coding-rules.md`, `dd-template.md` §11 | Kiểm tra exception handlers | ProblemDetails format | MAJOR |
| CODE-46 | Error Handling | Error codes consistent with DD/OpenAPI | Backend | `coding-rules.md`, `openapi-template.md` | So khớp error codes | Codes match | MAJOR |

### 11. Logging
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CODE-47 | Logging | Structured JSON log: timestamp, level, traceId, spanId, logger, message, context | All | `coding-rules.md`, `dd-template.md` §11, `coding-standard-template.md` | Kiểm tra log output sample | JSON format | MAJOR |
| CODE-48 | Logging | Key events logged per DD §11: request in/out, authZ, business rule, exception, slow query | Backend | `coding-rules.md`, `dd-template.md` §11 | Kiểm tra log statements | Events logged | MAJOR |
| CODE-49 | Logging | TraceId/SpanId propagated (MDC, React context) | Backend, Frontend | `coding-rules.md` | Kiểm tra trace propagation | TraceId propagated | MINOR |

### 12. Coding Convention & Type Safety
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CODE-50 | Convention | Naming convention: package (domain.module.layer), class (PascalCase), method (camelCase), constant (UPPER_SNAKE) | All | `coding-standard-template.md`, `coding-rules.md` | Kiểm tra code style | Convention followed | MINOR |
| CODE-51 | Convention | Package structure: `com.hrm.d{domain}.{module}.{layer}` | Backend | `coding-standard-template.md` | Kiểm tra package names | Structure correct | MINOR |
| CODE-52 | Type Safety | TypeScript strict mode (no `any`, strict null checks) | Frontend | `coding-rules.md`, `coding-standard-template.md` | `tsc --noEmit` | No type errors | MAJOR |
| CODE-53 | Type Safety | Java: no raw types, proper generics, Optional for nullable returns | Backend | `coding-rules.md` | Kiểm tra code | Type safe | MAJOR |

### 13. Maintainability & Performance
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CODE-54 | Maintainability | Cyclomatic complexity < 10 per method | All | `coding-standard-template.md` | Static analysis (SonarQube, etc.) | Complexity low | MINOR |
| CODE-55 | Maintainability | No duplicate code (DRY) — extract common logic | All | `coding-standard-template.md` | Static analysis | No duplication | MINOR |
| CODE-56 | Performance | No N+1 queries (fetch joins, batch loading) | Backend | `coding-rules.md`, `dd-template.md` | Kiểm tra repository queries | No N+1 | MAJOR |
| CODE-57 | Performance | Pagination for list endpoints (Pageable, cursor) | Backend | `coding-rules.md`, `dd-template.md` | Kiểm tra list endpoints | Pagination implemented | MAJOR |
| CODE-58 | Performance | Caching per NFR (Redis, Caffeine) where DD specifies | Backend | `coding-rules.md`, `dd-template.md` §13 | Kiểm tra cache usage | Cache used | MAJOR |

### 14. Dependency Changes
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CODE-59 | Dependencies | No unauthorized dependency additions (check pom.xml, package.json vs baseline) | All | `coding-rules.md`, `change-management-rules.md` | Diff dependency files | No new deps without approval | MAJOR |
| CODE-60 | Dependencies | No vulnerable dependencies (CVE check via OWASP/npm audit) | All | `security-rules.md` | Run dependency check | No critical CVE | CRITICAL |

### 15. Unit Tests & Integration Tests
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CODE-61 | Testing | Unit tests exist for business logic (Service layer) — coverage per `quality-gates.md#code` | Backend | `testing-rules.md`, `quality-gates.md#code` | Run unit tests, check coverage | Coverage ≥ threshold | MAJOR |
| CODE-62 | Testing | Unit tests use test seams (Repository, External API, Domain Service, Time, Random/UUID interfaces) | Backend | `testing-rules.md`, `dd-template.md` §13 | Kiểm tra test mocks | Test seams used | MAJOR |
| CODE-63 | Testing | Integration tests for Controller + Service + Repository (Testcontainers) | Backend | `testing-rules.md` | Run integration tests | Integration tests pass | MAJOR |
| CODE-64 | Testing | Frontend unit tests (Vitest) for components, hooks, utils | Frontend | `testing-rules.md` | Run frontend tests | FE tests pass | MAJOR |
| CODE-65 | Testing | Test data: synthetic only, no real data | All | `testing-rules.md`, `security-rules.md` | Kiểm tra test fixtures | Synthetic only | CRITICAL |

### 16. Build, Lint, Type Check (Dynamic Verification)
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CODE-66 | Build | `./mvnw clean verify` passes (backend) | Backend | `coding-rules.md` | Run command | Build success | CRITICAL |
| CODE-67 | Build | `npm run build` passes (frontend) | Frontend | `coding-rules.md` | Run command | Build success | CRITICAL |
| CODE-68 | Lint | `npm run lint` passes (ESLint) | Frontend | `coding-rules.md` | Run command | Lint pass | MAJOR |
| CODE-69 | Type Check | `tsc --noEmit` passes | Frontend | `coding-rules.md` | Run command | Type check pass | MAJOR |
| CODE-70 | Checkstyle | `./mvnw checkstyle:check` passes (backend) | Backend | `coding-rules.md` | Run command | Checkstyle pass | MAJOR |

### 17. Git Diff & Change Scope
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CODE-71 | Scope | Git diff chỉ chứa changes trong approved scope (domain, function) | All | `change-management-rules.md`, `git-rules.md` | `git diff --stat` | Scope matches | MAJOR |
| CODE-72 | Scope | No unrelated refactoring, formatting, or whitespace changes | All | `git-rules.md` | `git diff` review | Clean diff | MINOR |
| CODE-73 | Scope | Commit messages follow convention (type(scope): subject) | All | `git-rules.md` | Kiểm tra commit log | Convention followed | MINOR |

### 18. Regression Risk
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| CODE-74 | Regression | Impact Analysis done for changes affecting existing behavior | All | `change-management-rules.md`, `analyze-change-request` skill | Kiểm tra IA artifact | IA present | MAJOR |
| CODE-75 | Regression | Regression tests updated/added for changed logic | All | `testing-rules.md` | Kiểm tra test changes | Regression tests | MAJOR |

---

## Scoring & Gate Decision

| Criteria | Result |
|---|---|
| All CODE-01 to CODE-75 PASS | **PASS** → Proceed to Test Case creation |
| Any FAIL | **FAIL** → Fix task (`implement-code` with CR/Impact Analysis) → Re-review |
| Any NEED_HUMAN | **NEED_HUMAN** → Block until Human answer |

**Minor remain**: Allowed với impact documented (style, naming, formatting, minor logging improvement — không đổi meaning/block stage).

---

## Review Record

| Review ID | Gate | Target | Reviewer | Date | Result |
|---|---|---|---|---|---|
| REVIEW-CODE-{SCOPE}-{REV} | Code | Code-{domain}-{commit-sha} | {Name} | {Date} | PASS/FAIL/NEED_HUMAN |

---

## Review & Human Approval Record (Checklist)

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-CODE-REVIEW-CHECKLIST v1.0 / Draft 2026-12-07 | **PENDING** | - | - | - |