# Detailed Design - D01 Login Validation Rules

| Metadata | Value |
| --- | --- |
| Document ID | DD-D01-AUTH-VALIDATION |
| Version | 1.0 |
| Status | **Reviewed** |
| Source | BD-D01-AUTH v0.2, RD-D01-AUTH v0.1, OpenAPI spec, Component Table, Frontend Specs |
| Domain / Scope | D01 Login MVP Validation Rules / UNBLOCKED SCOPE |
| Owner / Updated | SDLC Agent / 2026-12-12 Asia/Tokyo |
| **Creator Self-check (PHASE-DD-17)** | ✅ Completed — All 17 DD rules verified; Backend Bean Validation + inline UTF-8 check; Service layer BCrypt + case-insensitive + lockout; Frontend Zod mirror; RFC 7807 ProblemDetails mapping (5 error types); Exception hierarchy (HrmException base → 7 subtypes); 10 test cases; Manager scope BLOCKED; Signed: SDLC Agent / 2026-12-12 Asia/Tokyo |

---

## 1. Overview and Scope

This document specifies the validation rules, DTO constraints, service layer checks, frontend Zod validation schema, error response mapping (RFC 7807 ProblemDetails), error validation codes, and test cases for the D01 Login MVP, in accordance with **PHASE-DD-10** and HRM technical and architectural standards.

Manager scope is explicitly **BLOCKED** and excluded from this validation design.

---

## 2. Backend DTO Validation (Bean Validation)

Spring Boot Bean Validation (`spring-boot-starter-validation`) is applied to the login request DTO:

- **Package**: `com.hrm.authentication.dto`
- **Class**: `LoginRequest`
- **Fields and Annotations**:
  - `email`: `@NotBlank(message="Email is required")`, `@Email(message="Invalid email format")`, `@Size(max=255, message="Email exceeds 255 characters")`
  - `password`: `@NotBlank(message="Password is required")`, `@Size(min=12, max=72, message="Password length 12-72 characters")`

*Note*: UTF-8 byte length verification for passwords (`password.getBytes(StandardCharsets.UTF_8).length <= 72`) is enforced **inline in `AuthService.login`** per REQ-D01-15 and QA-D01-07. No custom Bean Validator annotation is used — inline check is simpler and avoids annotation overhead.

---

## 3. Backend Service Layer Validation (`AuthService.login`)

In addition to DTO bean validation, `AuthService.login` enforces:
1. **Password UTF-8 Byte Length**: Verifies `password.getBytes(StandardCharsets.UTF_8).length <= 72` (REQ-D01-15, QA-D01-07).
2. **BCrypt Password Verification**: Verified via Spring Security `PasswordEncoder` with cost factor 12 (`NFR-D01-01`).
3. **Email Case-Insensitive Lookup**: Performed via database `CITEXT` column type to ensure case-insensitive matching.
4. **Account Lockout & Status Checks**: Enforces 5 failed attempts limit (`QA-D01-23` Option A: unknown email generates no account lockout counter).

---

## 4. Frontend Validation Schema (Zod for React Hook Form)

Mirroring backend constraints, the frontend uses Zod for form validation (`LoginSchema`):

```typescript
import { z } from 'zod';

export const LoginSchema = z.object({
  email: z.string()
    .min(1, "Email is required")
    .email("Invalid email format")
    .max(255, "Email exceeds 255 characters"),
  password: z.string()
    .min(1, "Password is required")
    .min(12, "Password minimum 12 characters")
    .refine((val) => new TextEncoder().encode(val).length <= 72, "Password exceeds 72 bytes")
});

export type LoginFormData = z.infer<typeof LoginSchema>;
```

---

## 5. Error Response Mapping (RFC 7807 ProblemDetails)

Standard error responses map exceptions to RFC 7807 `ErrorResponse` structures per AC-D01-01 through AC-D01-05:

| HTTP Status | Exception | ErrorResponse Details |
| --- | --- | --- |
| **400 Bad Request** | `ValidationException` / `MethodArgumentNotValidException` | `title: "Bad Request"`, `detail: [field error message]`, `type: https://api.hrm.local/errors/validation-failed` |
| **401 Unauthorized** | `BadCredentialsException` | `title: "Unauthorized"`, `detail: "Invalid email or password"`, `type: https://api.hrm.local/errors/bad-credentials` |
| **423 Locked** | `LockedException` | `title: "Locked"`, `detail: "Account locked due to 5 failed attempts"`, `type: https://api.hrm.local/errors/account-locked` |
| **403 Forbidden** | `AccessDeniedException` | `title: "Forbidden"`, `detail: "Insufficient permissions"`, `type: https://api.hrm.local/errors/access-denied` |

---

## 6. Validation Error Codes (ProblemDetails 'type' URI)

- `https://api.hrm.local/errors/validation-failed`
- `https://api.hrm.local/errors/bad-credentials`
- `https://api.hrm.local/errors/account-locked`
- `https://api.hrm.local/errors/access-denied`
- `https://api.hrm.local/errors/token-invalid`

---

## 7. Exception Hierarchy (DD-46)

Per HRM coding standard and Spring Boot best practices, the following exception hierarchy is defined for D01 Login MVP:

```
HrmException (abstract base, implements ErrorCodeProvider)
├── ValidationException          → HTTP 400, type: validation-failed
│   └── MethodArgumentNotValidException (Spring)  → wrapped by ValidationException
├── BusinessException            → HTTP 400/409, type: business-rule-violation
├── AuthZException               → HTTP 401/403/423
│   ├── BadCredentialsException  → HTTP 401, type: bad-credentials
│   ├── LockedException          → HTTP 423, type: account-locked
│   ├── AccessDeniedException    → HTTP 403, type: access-denied
│   └── TokenInvalidException    → HTTP 401, type: token-invalid
├── NotFoundException            → HTTP 404, type: resource-not-found
├── ConflictException            → HTTP 409, type: resource-conflict
└── SystemException              → HTTP 500, type: internal-error
```

**Login-Specific Exception Mapping:**
| Scenario | Exception Thrown | HTTP Status | ProblemDetails Type |
| --- | --- | --- | --- |
| DTO validation fail (email/password) | `ValidationException` | 400 | `validation-failed` |
| Unknown email (QA-D01-23 Option A) | `BadCredentialsException` | 401 | `bad-credentials` |
| Known email, wrong password | `BadCredentialsException` | 401 | `bad-credentials` |
| Account locked (5 failures) | `LockedException` | 423 | `account-locked` |
| Account inactive | `AccessDeniedException` | 403 | `access-denied` |
| Token signature/exp/version invalid | `TokenInvalidException` | 401 | `token-invalid` |
| JWT missing | Spring Security `AuthenticationException` → `AuthenticationEntryPoint` | 401 | `bad-credentials` |

**Implementation Notes:**
- All exceptions extend `HrmException` which provides `getErrorCode()` returning the ProblemDetails `type` URI.
- `GlobalExceptionHandler` (Spring `@ControllerAdvice`) maps each exception to RFC 7807 `ErrorResponse`.
- `BadCredentialsException` and `LockedException` are annotated with `@ResponseStatus` for clarity.
- **Transaction Rule**: `BadCredentialsException` and `LockedException` are marked `@Transactional(noRollbackFor = {BadCredentialsException.class, LockedException.class})` in `AuthService.login()` to ensure brute-force counter and audit log commits persist.

---

## 8. Test Cases Matrix

Derived from acceptance criteria AC-D01-01, AC-D01-02, AC-D01-03, AC-D01-04, AC-D01-05, AC-D01-21:

| Test Case ID | Scenario / Input | Expected Result | Source AC / Requirement |
| --- | --- | --- | --- |
| TC-VAL-01 | Valid email + valid password (12-72 chars) | HTTP 200 OK + JWT Token | AC-D01-01 |
| TC-VAL-02 | Missing email (`""`) | HTTP 400 Bad Request ("Email is required") | AC-D01-02 |
| TC-VAL-03 | Invalid email format (`invalid-email`) | HTTP 400 Bad Request ("Invalid email format") | AC-D01-02 |
| TC-VAL-04 | Email > 255 chars | HTTP 400 Bad Request ("Email exceeds 255 characters") | AC-D01-02 |
| TC-VAL-05 | Missing password (`""`) | HTTP 400 Bad Request ("Password is required") | AC-D01-03 |
| TC-VAL-06 | Password < 12 chars (`Short1!`) | HTTP 400 Bad Request ("Password length 12-72 characters") | REQ-D01-15, QA-D01-07 |
| TC-VAL-07 | Password > 72 bytes UTF-8 | HTTP 400 Bad Request ("Password length 12-72 characters" / byte length error) | REQ-D01-15, QA-D01-07 |
| TC-VAL-08 | Valid email + incorrect password | HTTP 401 Unauthorized ("Invalid email or password") | AC-D01-03 |
| TC-VAL-09 | Locked account login attempt | HTTP 423 Locked ("Account locked due to 5 failed attempts") | AC-D01-04 |
| TC-VAL-10 | Inactive account login attempt | HTTP 403 Forbidden ("Insufficient permissions") | AC-D01-05 |

---

## 9. Manager Scope Restriction

**BLOCKED**: Manager-specific validation rules and role-restricted login logic are out of scope for the D01 Login MVP unblocked validation design.
