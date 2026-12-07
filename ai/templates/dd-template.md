# Detailed Design (DD) Template — {{Title}}

| Metadata | Giá trị |
| --- | --- |
| Document ID | {{Document ID}} |
| Version | {{Version}} |
| Status | Draft |
| Related Documents | {{ID, link, version và approval evidence của BD đã approve}} |
| Domain / Scope | {{Phạm vi}} |
| Owner / Updated | {{Người phụ trách / thời điểm + múi giờ}} |

> Template v2 — Pending Human Approval. Sao chép sang `docs/design/`; thay metadata/placeholder; không ghi đè template. ID là placeholder, không áp chuẩn ID toàn dự án. N/A cần lý do; thiếu thông tin ghi Pending/Q&A. Không dữ liệu thật hoặc secret. Template này **không** phê duyệt tài liệu sinh ra.

Áp dụng [Quality Gates](../quality-gates.md), [Project Rules](../rules/global/project-rules.md §GLOBAL-PROJ-06,08,09,10), [Review Rules](../rules/phases/review-rules.md §PHASE-REVIEW-05,07,08,10), [AI Governance Rules](../rules/global/ai-governance-rules.md §GLOBAL-AI-06,07), [Coding Rules](../rules/coding-rules.md), [Database Rules](../rules/database-rules.md), [Security Rules](../rules/security-rules.md), [Testing Rules](../rules/testing-rules.md), [OpenAPI Template](openapi-template.md), [Migration Template](migration-template.md), [Coding Standard Template](coding-standard-template.md) và [Traceability Matrix](traceability-matrix-template.md).

## 1. Phạm vi & Mapping

| DD ID | BD ID | Component / Operation / Màn hình | Trách nhiệm |
| --- | --- | --- | --- |
| {{DD-xx}} | {{BD-FN-xx / BD-API-xx / BD-SCR-xx}} | {{Tên class/service/controller/repository/table}} | {{Mô tả chi tiết trách nhiệm triển khai}} |

## 2. Contract & Xử lý (API / Service / Use Case)

| DD ID | Input / Validation | Output / Error | Quyền / Phạm vi Dữ liệu | OpenAPI Operation / Link |
| --- | --- | --- | --- | --- |
| {{DD-xx}} | {{Chi tiết: field, type, constraints, validation rules}} | {{Chi tiết: response schema, error codes, messages}} | {{Nguồn policy: PERM/BD-AUTH/Q&A}} | {{Link OpenAPI spec hoặc N/A + lý do}} |

### 2.1 Sequence / Algorithm Details (khi cần)
{{State transition, ngoại lệ, transaction boundary, concurrency control, idempotency key, UI behavior. Không tự chọn policy thiếu — tham chiếu Q&A hoặc tạo Q&A mới.}}

```mermaid
sequenceDiagram
  participant Client
  participant Controller
  participant Service
  participant Repository
  participant DB
  Client->>Controller: {{Request}}
  Controller->>Service: {{Validated input}}
  Service->>Repository: {{Business logic}}
  Repository->>DB: {{SQL}}
  DB-->>Repository: {{Result}}
  Repository-->>Service: {{Entity}}
  Service-->>Controller: {{DTO}}
  Controller-->>Client: {{Response}}
```

### 2.2 State Transitions (cho entity có lifecycle)
| Entity | Current State | Event | Next State | Guard Condition | Action / Side Effect |
| --- | --- | --- | --- | --- | --- |
| {{Entity}} | {{State}} | {{Event}} | {{State}} | {{Condition}} | {{Action}} |

### 2.3 Concurrency & Idempotency
| Operation | Strategy | Implementation Detail |
| --- | --- | --- |
| {{Operation}} | {{Optimistic Lock / Pessimistic Lock / Idempotency Key / None}} | {{Version field / Lock timeout / Key header / N/A}} |

## 3. Data & Flyway (Physical Schema)

| DD ID | Entity / Field / Constraint / Index | Owner | Migration / Compatibility / Recovery | Nguồn BD/RD |
| --- | --- | --- | --- | --- |
| {{DD-xx}} | {{Table: column, type, nullable, default, PK, FK, UK, Check, Index}} | {{Module/Domain}} | {{Kế hoạch migration, backward/forward compatibility, rollback plan — không SQL chạy thật}} | {{BD-DATA-xx / RD IDs}} |

### 3.1 Table Definitions (per entity)
#### Table: `{{table_name}}`
| Column | Type | Nullable | Default | PK | FK | UK | Check | Index | Description |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| {{col}} | {{type}} | {{Y/N}} | {{value}} | {{Y/N}} | {{ref}} | {{Y/N}} | {{expr}} | {{Y/N}} | {{Business meaning}} |

> Migration SQL chi tiết dùng [Migration Template](migration-template.md). DD chỉ định nghĩa schema logic và kế hoạch.

### 3.2 Flyway Migration Plan
| Migration ID | Description | Type | Compatibility | Rollback Plan |
| --- | --- | --- | --- | --- |
| {{V{R}__{desc}}} | {{Mô tả}} | {{Schema/Data/Reference}} | {{Backward/Forward/Both/None}} | {{SQL hoặc N/A + lý do}} |

## 4. Cấu hình, Security & Test Seam

| DD ID | Dependency / Cấu hình (không chứa secret) | Test Scenario / Error Path | RD / AC ID |
| --- | --- | --- | --- |
| {{DD-xx}} | {{Tên biến/cơ chế hoặc Pending}} | {{Kịch bản: happy path, validation error, authz fail, not found, concurrency, timeout}} | {{IDs}} |

### 4.1 Configuration Properties
| Property Key | Default | Environment Override | Description | Secret? |
| --- | --- | --- | --- | --- |
| {{key}} | {{value}} | {{Y/N}} | {{Mô tả}} | {{No (secrets dùng Secrets Manager/.env)}} |

### 4.2 Security Considerations
| Aspect | Decision / Implementation | Source |
| --- | --- | --- |
| Input Validation | {{Whitelist/Allowlist, sanitization, size limits}} | {{Security Rules / OWASP}} |
| Output Encoding | {{Context-aware encoding}} | {{Security Rules}} |
| Authentication | {{JWT HS256 validation, token_version check}} | {{D01 BD / PERM-D01-AUTH}} |
| Authorization | {{RBAC + Data Scope evaluation per endpoint}} | {{BD-AUTH / PERM}} |
| Audit Logging | {{Events logged, retention, no secrets}} | {{BD / Security Rules}} |
| Rate Limiting | {{Per endpoint / per user / IP}} | {{NFR / Security Rules}} |
| CORS / CSP | {{Allowlist only, restrictive}} | {{D01 BD / Security Rules}} |

### 4.3 Test Seams (để unit/integration test)
| Component | Interface / Port | Mock Strategy | Test Data Builder |
| --- | --- | --- | --- |
| {{Service/Repository/Client}} | {{Interface name}} | {{Mockito / WireMock / Testcontainers}} | {{Builder class / fixture}} |

## 5. Traceability Matrix

| BD ID | DD ID | OpenAPI Operation | Code File/Symbol | Migration | Test Case |
| --- | --- | --- | --- | --- | --- |
| {{BD-FN-xx / BD-API-xx}} | {{DD-xx}} | {{Link/Path}} | {{Package.Class.method / migration file}} | {{Pending / Not created}} | {{Pending / Not created}} |

## 6. Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
| --- | --- | --- | --- | --- |
| {{Link hoặc Pending}} | Pending | {{Cần chỉ định}} | {{Pending}} | {{Pending}} |

> Chỉ ghi Approve / Request changes / Reject khi có quyết định thực tế đúng phiên bản. Template hoặc AI Review PASS **không** phê duyệt tài liệu sinh ra. DD/OpenAPI review cùng nhau; Q&A chặn Code.