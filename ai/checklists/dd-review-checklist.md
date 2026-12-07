# DD Review Checklist — HRM

| Metadata | Giá trị |
|---|---|
| Document ID | DD-REVIEW-CHECKLIST |
| Version | 1.0 |
| Status | **Approved for AI Review** |
| Related Documents | `ai/rules/phases/dd-rules.md`, `ai/rules/phases/review-rules.md`, `ai/quality-gates.md#dd`, `ai/templates/dd-template.md`, `ai/templates/openapi-template.md`, `ai/templates/migration-template.md`, `ai/templates/coding-standard-template.md`, `ai/checklists/common-review-checklist.md` |

---

## Mục đích

Checklist cho **DD Review Gate**. Dùng cho `create-dd` và `review-dd` skills. Kiểm tra Detailed Design và OpenAPI spec trước Code gate.

Reviewer đánh giá từng item: **PASS / FAIL / NEED_HUMAN / N/A**.

---

## 19 Review Criteria

### 1. Component & Interface Design
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| DD-01 | Component | Component Responsibility table complete: ID, Responsibility, Interface, Dependencies, BD trace | DD | `dd-rules.md` PHASE-DD-02, `dd-template.md` §2 | Kiểm tra §2 table | Table đầy đủ 5 cột | MAJOR |
| DD-02 | Component | Mọi BD Function có mapping đến DD Component | DD | `dd-rules.md` PHASE-DD-02 | Cross-check BD Function ↔ DD Component | Mapping 1:1 hoặc n:1 | MAJOR |
| DD-03 | Interface | Interface definition: method signature, input/output, exceptions, transaction, concurrency | DD | `dd-rules.md` PHASE-DD-03, `dd-template.md` §3 | Kiểm tra §3 per method | 7 elements per public method | CRITICAL |
| DD-04 | Interface | Method specs match BD processing flow steps | DD | `dd-rules.md` PHASE-DD-03 | Cross-check BD Flow ↔ DD Methods | Flow steps covered | MAJOR |

### 2. OpenAPI Contract
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| DD-05 | OpenAPI | OpenAPI 3.0.3 valid (syntax, schema) | DD | `openapi-template.md`, `dd-rules.md` PHASE-DD-04 | Validate với OpenAPI validator | Valid spec | CRITICAL |
| DD-06 | OpenAPI | x-hrm-traceability present với all fields: bdFunctionId, ddId, acIds[], nfrIds[], scopeInterface? | DD | `dd-rules.md` PHASE-DD-04, `openapi-template.md` | Kiểm tra extension object | Traceability fields đầy đủ | MAJOR |
| DD-07 | OpenAPI | Mọi BD API Overview endpoint có OpenAPI operation | DD | `dd-rules.md` PHASE-DD-04 | Cross-check BD API ↔ OpenAPI paths | Mapping complete | MAJOR |
| DD-08 | OpenAPI | Request/Response schemas match DD method specs | DD | `dd-rules.md` PHASE-DD-04 | So khớp DD §3 ↔ OpenAPI schemas | Schemas consistent | CRITICAL |
| DD-09 | OpenAPI | All status codes covered: 200, 400, 401, 403, 404, 409, 422, 429, 500 | DD | `dd-rules.md` PHASE-DD-04, `security-rules.md` | Kiểm tra responses per operation | Error responses complete | MAJOR |
| DD-10 | OpenAPI | ProblemDetails format (RFC 7807) cho error responses | DD | `dd-rules.md` PHASE-DD-04, `security-rules.md` | Kiểm tra error schema | ProblemDetails format | MAJOR |

### 3. Validation Design
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| DD-11 | Validation | Bean Validation annotations trên DTO match DD §9 | DD | `dd-rules.md` PHASE-DD-09, `dd-template.md` §9 | Kiểm tra DTO annotations | Annotations match specs | MAJOR |
| DD-12 | Validation | Custom validators implemented (logic, error code, message) | DD | `dd-rules.md` PHASE-DD-09 | Kiểm tra validator classes | Custom validators present | MAJOR |
| DD-13 | Validation | Validation Groups (Create, Update, Patch) defined | DD | `dd-rules.md` PHASE-DD-09 | Kiểm tra Groups | Groups defined | MINOR |
| DD-14 | Validation | i18n keys cho validation messages | DD | `dd-rules.md` PHASE-DD-09 | Kiểm tra message keys | Keys defined | MINOR |
| DD-15 | Validation | Frontend mirror (Zod/Yup) present và in sync | DD | `dd-rules.md` PHASE-DD-09 | Kiểm tra frontend validation | Mirror schema present | MAJOR |

### 4. Authorization & Data Scope
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| DD-16 | AuthZ | Endpoint security: BearerAuth defined | DD | `dd-rules.md` PHASE-DD-10, `openapi-template.md` | Kiểm tra security scheme | BearerAuth present | CRITICAL |
| DD-17 | AuthZ | Data Scope enforcement per DD §10: Admin/Manager/Employee | DD | `dd-rules.md` PHASE-DD-10, `security-rules.md` | Kiểm tra scope rules | 3-level scope enforced | CRITICAL |
| DD-18 | AuthZ | ScopeInterface flag cho cross-domain calls | DD | `dd-rules.md` PHASE-DD-10 | Kiểm tra x-hrm-traceability | scopeInterface present | MAJOR |
| DD-19 | AuthZ | Permission check: resource, action, role, scope condition | DD | `dd-rules.md` PHASE-DD-10 | Kiểm tra authZ spec per endpoint | 4 fields per endpoint | MAJOR |

### 5. State, Transaction & Concurrency
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| DD-20 | Transaction | Transaction boundary per UC (DD §6): boundary, isolation, rollback, timeout | DD | `dd-rules.md` PHASE-DD-06, `dd-template.md` §6 | Kiểm tra §6 table | 4 fields per UC | CRITICAL |
| DD-21 | Transaction | Isolation level specified (READ_COMMITTED, REPEATABLE_READ, SERIALIZABLE) | DD | `dd-rules.md` PHASE-DD-06 | Kiểm tra isolation level | Level specified | MAJOR |
| DD-22 | Transaction | Rollback conditions: exception types, business rule violation | DD | `dd-rules.md` PHASE-DD-06 | Kiểm tra rollback conditions | Conditions specific | MAJOR |
| DD-23 | Concurrency | Concurrency strategy per entity/operation: Optimistic/Pessimistic, Retry, Deadlock prevention | DD | `dd-rules.md` PHASE-DD-07, `dd-template.md` §7 | Kiểm tra §7 table | Strategy per entity | MAJOR |
| DD-24 | Concurrency | Version column (Optimistic) / Lock timeout (Pessimistic) defined | DD | `dd-rules.md` PHASE-DD-07 | Kiểm tra implementation detail | Column/timeout defined | MAJOR |

### 6. Database Schema & Migration
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| DD-25 | Schema | Physical Schema (DD §5) complete: all columns, PK, FK, Index, Check, Partition | DD | `dd-rules.md` PHASE-DD-05, `dd-template.md` §5 | Kiểm tra §5 tables | Schema complete | CRITICAL |
| DD-26 | Schema | Owner domain clear per table (Owned / Cross-ref Read-only) | DD | `dd-rules.md` PHASE-DD-05 | Kiểm tra ownership column | Owner domain | MAJOR |
| DD-27 | Schema | Naming convention: snake_case, prefix domain (d01_, d02_) | DD | `database-rules.md`, `dd-rules.md` | Kiểm tra table/column names | Convention followed | MAJOR |
| DD-28 | Migration | Flyway Migration (DD §6) metadata complete: DD Ref, IA ID, Type, Compat, Lock, Downtime, Rollback, Test Plan | DD | `dd-rules.md` PHASE-DD-06, `migration-template.md` | Kiểm tra migration file headers | Metadata complete | CRITICAL |
| DD-29 | Migration | Per-domain folder structure: `db/migration/d{domain}/` | DD | `database-rules.md`, `dd-rules.md` | Kiểm tra folder structure | Correct folder | MAJOR |
| DD-30 | Migration | Compatibility: BACKWARD compatible (ADD COLUMN, CREATE INDEX CONCURRENTLY) | DD | `database-rules.md`, `dd-rules.md` | Kiểm tra migration type | BACKWARD compatible | CRITICAL |
| DD-31 | Migration | No modification of applied migrations | DD | `database-rules.md` | Kiểm tra git history | Applied migrations immutable | CRITICAL |

### 7. Data Mapping & Frontend Components
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| DD-32 | Mapping | Data Mapping rules (DD §12): MapStruct/manual, Rules (nullable, enum, date ISO8601, collection) | DD | `dd-rules.md` PHASE-DD-12, `dd-template.md` §12 | Kiểm tra §12 rules | Mapping rules defined | MAJOR |
| DD-33 | Frontend | Frontend Component (DD §8): all 8 elements (ID, Props, State, Events, API, Lifecycle, A11y, Responsive) | DD | `dd-rules.md` PHASE-DD-08, `dd-template.md` §8 | Kiểm tra §8 table | 8 elements per component | MAJOR |
| DD-34 | Frontend | Component tree matches BD screen design | DD | `dd-rules.md` PHASE-DD-08 | Cross-check BD Screen ↔ DD Components | Tree matches | MAJOR |

### 8. Security Controls (DD §10)
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| DD-35 | Security | Input validation (all inputs validated) | DD | `dd-rules.md` PHASE-DD-10, `security-rules.md` | Kiểm tra §10 checklist | Input validation | CRITICAL |
| DD-36 | Security | Output encoding (XSS prevention) | DD | `dd-rules.md` PHASE-DD-10, `security-rules.md` | Kiểm tra §10 checklist | Output encoding | CRITICAL |
| DD-37 | Security | SQLi prevention (parameterized queries, no string concat) | DD | `dd-rules.md` PHASE-DD-10, `security-rules.md` | Kiểm tra §10 checklist | Parameterized queries | CRITICAL |
| DD-38 | Security | CSRF protection (SameSite, CSRF token) | DD | `dd-rules.md` PHASE-DD-10, `security-rules.md` | Kiểm tra §10 checklist | CSRF protection | MAJOR |
| DD-39 | Security | CORS policy defined (origins, methods, headers) | DD | `dd-rules.md` PHASE-DD-10, `security-rules.md` | Kiểm tra §10 checklist | CORS policy | MAJOR |
| DD-40 | Security | CSP directives defined | DD | `dd-rules.md` PHASE-DD-10, `security-rules.md` | Kiểm tra §10 checklist | CSP defined | MINOR |
| DD-41 | Security | Rate limiting (per endpoint/IP/user) | DD | `dd-rules.md` PHASE-DD-10, `security-rules.md` | Kiểm tra §10 checklist | Rate limit specs | MAJOR |
| DD-42 | Security | Audit logging (key events: authZ decision, business rule eval, exception, sensitive data access) | DD | `dd-rules.md` PHASE-DD-10, `security-rules.md` | Kiểm tra §10 checklist | Audit events defined | CRITICAL |
| DD-43 | Security | Secret injection (no hardcode, externalized config) | DD | `dd-rules.md` PHASE-DD-10, `security-rules.md` | Kiểm tra §10 checklist | No secrets | CRITICAL |

### 9. Logging, Error Handling & Configuration
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| DD-44 | Logging | JSON log format: timestamp, level, traceId, spanId, logger, message, context | DD | `dd-rules.md` PHASE-DD-11, `coding-standard-template.md` | Kiểm tra log format spec | JSON format defined | MAJOR |
| DD-45 | Logging | Key events logged: request in/out, authZ decision, business rule eval, exception, DB slow query | DD | `dd-rules.md` PHASE-DD-11 | Kiểm tra logged events | Events specified | MAJOR |
| DD-46 | Error Handling | Exception hierarchy: Base → Business/System/Validation/AuthZ/NotFound/Conflict | DD | `dd-rules.md` PHASE-DD-11, `dd-template.md` §11 | Kiểm tra exception classes | Hierarchy defined | MAJOR |
| DD-47 | Error Handling | ProblemDetails response per RFC 7807 | DD | `dd-rules.md` PHASE-DD-11, `security-rules.md` | Kiểm tra error response | ProblemDetails format | MAJOR |
| DD-48 | Configuration | Config externalized (application.yml, env, Secrets Manager) | DD | `dd-rules.md` PHASE-DD-11, `security-rules.md` | Kiểm tra config design | No hardcoded config | MAJOR |

### 10. Non-functional Implementation
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| DD-49 | NFR | Caching strategy (Redis, Caffeine) per NFR target | DD | `dd-rules.md` PHASE-DD-13, `dd-template.md` §13 | Kiểm tra §13 | Caching design | MAJOR |
| DD-50 | NFR | Pagination, async processing, rate limiting per NFR | DD | `dd-rules.md` PHASE-DD-13 | Kiểm tra §13 | NFR implementations | MAJOR |
| DD-51 | NFR | Encryption (at rest, in transit) per NFR | DD | `dd-rules.md` PHASE-DD-13, `security-rules.md` | Kiểm tra §13 | Encryption design | CRITICAL |
| DD-52 | NFR | Retention, availability, disaster recovery per NFR | DD | `dd-rules.md` PHASE-DD-13 | Kiểm tra §13 | DR/Retention design | MAJOR |

### 11. Testability & Traceability
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| DD-53 | Testability | Test Seams (DD §13): Interfaces for Repository, External API, Domain Service, Time, Random/UUID | DD | `dd-rules.md` PHASE-DD-13, `dd-template.md` §13 | Kiểm tra §13 interfaces | 5 interfaces defined | MAJOR |
| DD-54 | Traceability | DD column populated in Traceability Matrix; Bidirectional check; x-hrm-traceability in OpenAPI | DD | `dd-rules.md` PHASE-DD-14, `traceability-matrix-template.md` | Kiểm tra matrix + OpenAPI | Matrix + traceability complete | MAJOR |
| DD-55 | Traceability | DD ↔ OpenAPI Consistency: Component IDs match x-hrm-traceability; No drift | DD | `dd-rules.md` PHASE-DD-14 | Cross-check DD IDs ↔ OpenAPI | IDs consistent | CRITICAL |

### 12. Business Meaning Preservation & Coding Standard
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| DD-56 | Business | No Business Change: DD không thay đổi business meaning từ approved RD/BD | DD | `dd-rules.md` PHASE-DD-15 | Compare DD vs RD/BD | Business meaning preserved | CRITICAL |
| DD-57 | Standard | Coding Standard Compliance: Matches `coding-standard-template.md` (naming, package, formatting, error handling, logging, security, testing) | DD | `dd-rules.md` PHASE-DD-16, `coding-standard-template.md` | Kiểm tra DD §17 | Standard compliance | MAJOR |
| DD-58 | Self-Check | Self-check signed by Creator; All 17 rules verified | DD | `dd-rules.md` PHASE-DD-17 | Kiểm tra frontmatter/sign-off | Self-check complete | MAJOR |

---

## Scoring & Gate Decision

| Criteria | Result |
|---|---|
| All DD-01 to DD-58 PASS | **PASS** → Proceed to Code & Test Case |
| Any FAIL | **FAIL** → Fix revision (`create-dd` with CR/Impact Analysis) → Re-review |
| Any NEED_HUMAN | **NEED_HUMAN** → Block until Human answer |

**Minor remain**: Allowed với impact documented (presentation/wording, không đổi meaning/block stage).

---

## Review Record

| Review ID | Gate | Target | Reviewer | Date | Result |
|---|---|---|---|---|---|
| REVIEW-DD-{SCOPE}-{REV} | DD | DD-{domain}-v{version} | {Name} | {Date} | PASS/FAIL/NEED_HUMAN |

---

## Review & Human Approval Record (Checklist)

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-DD-REVIEW-CHECKLIST v1.0 / Draft 2026-12-07 | **PENDING** | - | - | - |