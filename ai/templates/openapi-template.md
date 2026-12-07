# OpenAPI 3.0 Specification Template — {{Title}}

| Metadata | Giá trị |
| --- | --- |
| Document ID | {{Document ID}} |
| Version | {{Version}} (semver, sync với DD/API version) |
| Status | Draft |
| Related Documents | {{DD ID, BD ID, RD ID, version và approval evidence}} |
| Domain / Scope | {{Phạm vi API}} |
| Owner / Updated | {{Người phụ trách / thời điểm + múi giờ}} |

> Template v1 — Pending Human Approval. Sao chép sang `docs/openapi/` hoặc `backend/src/main/resources/openapi/`; thay metadata/placeholder; không ghi đè template. N/A cần lý do. Thiếu thông tin ghi Pending/Q&A. Chỉ dùng ví dụ dữ liệu tổng hợp (synthetic). Không bao giờ bao gồm credential, password, token thật hoặc dữ liệu nhân viên thật. Template này **không** phê duyệt tài liệu sinh ra.

Áp dụng [DD Template](dd-template.md), [Quality Gates](../quality-gates.md#dd), [Project Rules](../rules/global/project-rules.md §GLOBAL-PROJ-06,08,09,10), [Review Rules](../rules/phases/review-rules.md §PHASE-REVIEW-05,07,08,10), [AI Governance Rules](../rules/global/ai-governance-rules.md §GLOBAL-AI-06,07), [Security Rules](../rules/security-rules.md), [Coding Standard](coding-standard-template.md) và [Traceability Matrix](traceability-matrix-template.md).

---

## 1. OpenAPI Document (YAML/JSON)

> Dưới đây là template YAML. Copy và điền vào file `.yaml` hoặc `.json` riêng. Giữ sync với DD.

```yaml
openapi: "3.0.3"
info:
  title: "{{API Title}}"
  version: "{{Version}}"
  description: |
    {{Mô tả API cấp business. Tham chiếu BD/DD IDs.}}
    Base URL: {{Base URL hoặc {server.url}}}
  contact:
    name: "{{Team/Owner}}"
    email: "{{contact@email}}"
  license:
    name: "Proprietary"
    url: "https://company.com/license"
servers:
  - url: "{{Base URL: https://api.example.com/v1 hoặc http://localhost:8080/api}}"
    description: "{{Environment: Production / Staging / Local}}"
  - url: "{{Alternate server nếu có}}"
    description: "{{Description}}"

security:
  - BearerAuth: []  # Default security cho tất cả operations

tags:
  - name: "{{Domain/Feature Tag}}"
    description: "{{Mô tả nhóm API}}"
    externalDocs:
      description: "BD Document"
      url: "{{Link BD}}"

paths:
  {{#each endpoint}}
  /{{path}}:
    {{#each method}}
    {{@key}}:
      operationId: "{{operationId}}"
      summary: "{{Tóm tắt nghiệp vụ 1 dòng}}"
      description: |
        {{Mô tả chi tiết: business purpose, preconditions, postconditions, side effects.
        Tham chiếu: BD-FN-xx, DD-xx, AC-xx.}}
      tags:
        - "{{Tag name}}"
      security:
        - BearerAuth: []
      parameters:
        {{#each parameters}}
        - name: "{{name}}"
          in: "{{query/path/header/cookie}}"
          description: "{{Mô tả tham số}}"
          required: {{true/false}}
          deprecated: {{true/false}}
          schema:
            {{> schema_ref_or_inline}}
          example: "{{Giá trị synthetic}}"
          examples:
            {{#each examples}}
            {{@key}}:
              summary: "{{Tóm tắt}}"
              value: {{value}}
            {{/each}}
        {{/each}}
      requestBody:
        description: "{{Mô tả request body}}"
        required: {{true/false}}
        content:
          application/json:
            schema:
              {{> schema_ref_or_inline}}
            examples:
              {{#each request_examples}}
              {{@key}}:
                summary: "{{Tóm tắt}}"
                value: {{value}}
              {{/each}}
      responses:
        {{#each responses}}
        "{{@key}}":
          description: "{{Mô tả response}}"
          headers:
            {{#each headers}}
            {{@key}}:
              description: "{{Mô tả}}"
              schema:
                {{> schema_ref_or_inline}}
            {{/each}}
          content:
            application/json:
              schema:
                {{> schema_ref_or_inline}}
              examples:
                {{#each response_examples}}
                {{@key}}:
                  summary: "{{Tóm tắt}}"
                  value: {{value}}
                {{/each}}
            application/problem+json:  # RFC 7807 error format
              schema:
                $ref: "#/components/schemas/ProblemDetails"
              examples:
                {{#each error_examples}}
                {{@key}}:
                  summary: "{{Tóm tắt}}"
                  value: {{value}}
                {{/each}}
        {{/each}}
      callbacks: {}  # Nếu có webhook/callback
      deprecated: {{true/false}}
      x-traceability:
        bdFunctionId: "{{BD-FN-xx}}"
        ddId: "{{DD-xx}}"
        acIds: ["{{AC-xx}}"]
        nfrIds: ["{{NFR-xx}}"]
    {{/each}}
  {{/each}}

components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      bearerFormat: "JWT"
      description: |
        JWT HS256 token. Header: `Authorization: Bearer <token>`.
        Token TTL: 30 phút. Xem D01 BD cho token_version invalidation.

  schemas:
    {{#each schema}}
    {{@key}}:
      type: object
      description: "{{Mô tả business entity}}"
      {{#if discriminator}}
      discriminator:
        propertyName: "{{property}}"
        mapping: {{mapping}}
      {{/if}}
      required: {{#if required}}[{{required}}]{{else}}[]{{/if}}
      properties:
        {{#each properties}}
        {{@key}}:
          {{> property_schema}}
        {{/each}}
      {{#if example}}
      example: {{example}}
      {{/if}}
    {{/each}}

    # Standard Error Response (RFC 7807)
    ProblemDetails:
      type: object
      description: "Standard error format per RFC 7807"
      required: [type, title, status, detail, instance]
      properties:
        type:
          type: string
          format: uri
          description: "URI identifying error type"
          example: "https://api.example.com/errors/validation-failed"
        title:
          type: string
          description: "Short human-readable summary"
          example: "Validation Failed"
        status:
          type: integer
          format: int32
          minimum: 400
          maximum: 599
          description: "HTTP status code"
          example: 400
        detail:
          type: string
          description: "Human-readable explanation specific to this occurrence"
          example: "Email field is required"
        instance:
          type: string
          format: uri
          description: "URI identifying specific occurrence"
          example: "/api/auth/login"
        traceId:
          type: string
          description: "Correlation ID for debugging"
          example: "abc-123-def-456"
        errors:
          type: array
          description: "Detailed validation errors (optional)"
          items:
            type: object
            required: [field, code, message]
            properties:
              field:
                type: string
                example: "email"
              code:
                type: string
                example: "NOT_NULL"
              message:
                type: string
                example: "Email must not be empty"

    # Standard Pagination
    PageRequest:
      type: object
      properties:
        page:
          type: integer
          format: int32
          minimum: 0
          default: 0
          example: 0
        size:
          type: integer
          format: int32
          minimum: 1
          maximum: 100
          default: 20
          example: 20
        sort:
          type: array
          items:
            type: string
            pattern: "^[a-zA-Z_][a-zA-Z0-9_]*,(asc|desc)$"
          example: ["createdAt,desc"]

    PageResponse:
      type: object
      required: [content, pageable, totalElements, totalPages, last, first, number, size, numberOfElements, empty]
      properties:
        content:
          type: array
          items: {}  # Điền type cụ thể per endpoint
        pageable:
          $ref: "#/components/schemas/PageRequest"
        totalElements:
          type: integer
          format: int64
          example: 100
        totalPages:
          type: integer
          format: int32
          example: 5
        last:
          type: boolean
          example: false
        first:
          type: boolean
          example: true
        number:
          type: integer
          format: int32
          example: 0
        size:
          type: integer
          format: int32
          example: 20
        numberOfElements:
          type: integer
          format: int32
          example: 20
        empty:
          type: boolean
          example: false

  parameters:
    {{#each parameter}}
    {{@key}}:
      {{> parameter_schema}}
    {{/each}}

  responses:
    # Common error responses - reuse across endpoints
    UnauthorizedError:
      description: "JWT missing, invalid, or expired"
      content:
        application/problem+json:
          schema:
            $ref: "#/components/schemas/ProblemDetails"
          example:
            type: "https://api.example.com/errors/unauthorized"
            title: "Unauthorized"
            status: 401
            detail: "Invalid or expired token"
            instance: "/api/employees"
    ForbiddenError:
      description: "Authenticated but insufficient permissions (RBAC + Data Scope)"
      content:
        application/problem+json:
          schema:
            $ref: "#/components/schemas/ProblemDetails"
          example:
            type: "https://api.example.com/errors/forbidden"
            title: "Forbidden"
            status: 403
            detail: "Insufficient permissions for this resource"
            instance: "/api/employees/123"
    NotFoundError:
      description: "Resource not found"
      content:
        application/problem+json:
          schema:
            $ref: "#/components/schemas/ProblemDetails"
          example:
            type: "https://api.example.com/errors/not-found"
            title: "Not Found"
            status: 404
            detail: "Employee with id 123 not found"
            instance: "/api/employees/123"
    ValidationError:
      description: "Request validation failed"
      content:
        application/problem+json:
          schema:
            $ref: "#/components/schemas/ProblemDetails"
          example:
            type: "https://api.example.com/errors/validation-failed"
            title: "Validation Failed"
            status: 400
            detail: "Invalid request parameters"
            instance: "/api/employees"
            errors:
              - field: "email"
                code: "EMAIL_FORMAT"
                message: "Invalid email format"
    ConflictError:
      description: "Resource conflict (duplicate, version mismatch)"
      content:
        application/problem+json:
          schema:
            $ref: "#/components/schemas/ProblemDetails"
          example:
            type: "https://api.example.com/errors/conflict"
            title: "Conflict"
            status: 409
            detail: "Employee code EMP001 already exists"
            instance: "/api/employees"
    TooManyRequestsError:
      description: "Rate limit exceeded"
      content:
        application/problem+json:
          schema:
            $ref: "#/components/schemas/ProblemDetails"
          example:
            type: "https://api.example.com/errors/rate-limited"
            title: "Too Many Requests"
            status: 429
            detail: "Rate limit exceeded. Try again later."
            instance: "/api/auth/login"
    InternalServerError:
      description: "Unexpected server error"
      content:
        application/problem+json:
          schema:
            $ref: "#/components/schemas/ProblemDetails"
          example:
            type: "https://api.example.com/errors/internal"
            title: "Internal Server Error"
            status: 500
            detail: "An unexpected error occurred"
            instance: "/api/employees"

  headers:
    X-Request-ID:
      description: "Correlation ID for request tracing"
      schema:
        type: string
        format: uuid
      example: "abc-123-def-456"
    X-Response-Time:
      description: "Response time in milliseconds"
      schema:
        type: integer
      example: 42

  examples:
    {{#each example}}
    {{@key}}:
      {{> example_schema}}
    {{/each}}

  links: {}  # Nếu có HATEOAS/link relations
```

---

## 2. Schema Definition Guidelines

### 2.1 Property Schema Template
```yaml
propertyName:
  type: "{{string/integer/number/boolean/array/object}}"
  format: "{{date/date-time/uuid/email/uri...}}"
  description: "{{Business meaning, constraints, validation rules}}"
  {{#if enum}}enum: [{{values}}]{{/if}}
  {{#if minLength}}minLength: {{value}}{{/if}}
  {{#if maxLength}}maxLength: {{value}}{{/if}}
  {{#if minimum}}minimum: {{value}}{{/if}}
  {{#if maximum}}maximum: {{value}}{{/if}}
  {{#if pattern}}pattern: "{{regex}}"{{/if}}
  {{#if default}}default: {{value}}{{/if}}
  example: "{{Synthetic example value}}"
  {{#if nullable}}nullable: true{{/if}}
  {{#if readOnly}}readOnly: true{{/if}}
  {{#if writeOnly}}writeOnly: true{{/if}}
  {{#if deprecated}}deprecated: true{{/if}}
```

### 2.2 Common Patterns

| Pattern | Schema |
| --- | --- |
| **ID (UUID)** | `type: string, format: uuid, example: "550e8400-e29b-41d4-a716-446655440000"` |
| **Email** | `type: string, format: email, maxLength: 255, example: "user@example.com"` |
| **Timestamp** | `type: string, format: date-time, example: "2025-01-15T10:30:00Z"` |
| **Date** | `type: string, format: date, example: "2025-01-15"` |
| **Enum** | `type: string, enum: [VALUE1, VALUE2], example: "VALUE1"` |
| **Money (decimal)** | `type: number, format: decimal, multipleOf: 0.01, minimum: 0, example: 1234.56` |
| **Pagination** | `$ref: "#/components/schemas/PageRequest"` / `PageResponse` |

---

## 3. Naming Conventions

| Element | Convention | Example |
| --- | --- | --- |
| Operation ID | `{{domain}}{{Action}}{{Entity}}` | `authLogin`, `employeeList`, `leaveRequestCreate` |
| Path | `/api/{{domain-plural}}/{{resource}}` | `/api/employees`, `/api/leave-requests/{id}` |
| Path Parameter | `{resourceId}` (camelCase) | `{employeeId}`, `{leaveRequestId}` |
| Query Parameter | `camelCase` | `page`, `pageSize`, `sortBy`, `filterStatus` |
| Schema (Object) | `PascalCase` | `EmployeeResponse`, `LeaveRequestCreateRequest` |
| Schema Property | `camelCase` | `employeeId`, `hireDate`, `isActive` |
| Enum Values | `UPPER_SNAKE_CASE` | `ACTIVE`, `ON_LEAVE`, `TERMINATED` |
| Tag | `PascalCase` | `Employee`, `LeaveRequest`, `Auth` |

---

## 4. Required Annotations (x-traceability)

Mọi **operation** phải có extension `x-traceability`:

```yaml
x-traceability:
  bdFunctionId: "BD-D01-FN-01"
  ddId: "DD-D01-01"
  acIds: ["RD-D01-AC-01", "RD-D01-AC-02"]
  nfrIds: ["NFR-PERF-01", "NFR-SEC-01"]
```

---

## 5. Synthetic Examples Rules

- **Không dùng dữ liệu thật**: email, tên, số điện thoại, địa chỉ đều phải synthetic
- **Format chuẩn**: `user{{n}}@example.com`, `Employee {{n}}`, `090-{{n}}-{{n}}`
- **ID**: dùng UUID format hoặc sequence `EMP{{00001}}`
- **Date**: relative to current date, không hardcode năm quá khứ
- **Sensitive fields**: password = `"********"`, token = `"eyJhbGci..."` (masked)

---

## 6. Validation Checklist (Pre-Review)

| Check | Required |
| --- | --- |
| OpenAPI 3.0.3 spec valid (spectral/redocly lint pass) | ✅ |
| All operations have `operationId` unique | ✅ |
| All operations have `x-traceability` với BD/DD/AC/NFR IDs | ✅ |
| Security scheme `BearerAuth` defined và applied default | ✅ |
| Error responses reference `ProblemDetails` (RFC 7807) | ✅ |
| Pagination uses standard `PageRequest`/`PageResponse` | ✅ |
| All schemas have `description`, `example`, constraints | ✅ |
| No real data, credentials, PII in examples | ✅ |
| Enum values match BD/DD approved values | ✅ |
| Path params match controller @PathVariable names | ✅ |
| Response codes cover: 200/201, 400, 401, 403, 404, 409, 422, 429, 500 | ✅ |
| Deprecated operations marked `deprecated: true` + description | ✅ |

---

## 7. Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
| --- | --- | --- | --- | --- |
| {{Link hoặc Pending}} | Pending | {{Cần chỉ định}} | {{Pending}} | {{Pending}} |

> Chỉ ghi Approve / Request changes / Reject khi có quyết định thực tế đúng phiên bản. Template hoặc AI Review PASS **không** phê duyệt tài liệu sinh ra. OpenAPI review **cùng lúc** với DD review.