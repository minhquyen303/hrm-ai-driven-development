# Detailed Design Human Approval — DD-D01-AUTH v1.0

| Field | Value |
| --- | --- |
| Stage / Scope / Version | Design Review + Human Approval -- DD-D01-AUTH v1.0 (Login MVP unblocked scope) |
| Approver | Project Owner (minhquyen3031994) |
| Timestamp + Timezone | 2026-12-12 Asia/Tokyo |
| Decision | **APPROVE** |
| Review Link | ai/reviews/dd-d01-auth-review.md |
| Evidence | Human Approval message (M7.2 Design Approval & Coding MVP decision) |
| Exact Version / Scope | DD-D01-AUTH v1.0 — 7 artifacts: OpenAPI Spec, Flyway Migrations (V1/V2/V3), Component Responsibility Table (14 components), Sequence Diagrams (3), Frontend Component Specs (3), Validation Rules, Security Configuration. Unblocked scope: Admin & Employee roles; Manager AuthZ BLOCKED per QA-D01-21/22 (PENDING, default deny). |

---

## Approval Scope

This approval authorizes progression from **Detailed Design (DD) → Code** for the D01 Authentication & Authorization domain **for the unblocked Login MVP scope only**.

**Approved artifacts (all v1.0, Status: Reviewed, Creator Self-check DD-58 signed):**

| Artifact ID | Document | Scope |
| --- | --- | --- |
| DD-D01-AUTH-OPEN | OpenAPI 3.0.3 Spec | POST /api/auth/login, GET /api/me, POST /api/auth/logout |
| DD-D01-AUTH-MIG | Flyway Migrations | V1: accounts, V2: audit_logs, V3: seed_demo_accounts |
| DD-D01-AUTH-COMP | Component Responsibility Table | 14 components (Backend, Security, Frontend) |
| DD-D01-AUTH-SEQ | Sequence Diagrams | Login, Get Current User, Logout (with transaction boundaries) |
| DD-D01-AUTH-FE | Frontend Component Specs | LoginPage, AuthContext, TokenStorage (in-memory) |
| DD-D01-AUTH-VAL | Validation Rules | Bean Validation, inline UTF-8, Zod mirror, RFC 7807, Exception hierarchy |
| DD-D01-AUTH-SEC | Security Configuration | JWT HS256/30min, SecurityConfig, AuthZ Service, Rate limiting, Audit, Secrets |

**Functions APPROVED for Code (unblocked scope):**
| Function ID | Function Name | Status |
| --- | --- | --- |
| BD-D01-FN-01 | Authentication & Login Flow | ✅ Unblocked |
| BD-D01-FN-02 | Current User & Token Validation | ✅ Unblocked |
| BD-D01-FN-03 | Logout Flow | ✅ Unblocked |
| BD-D01-FN-04 | Authorization & Permission Evaluation | ⚠️ Partial — Admin & Employee scope approved; **Manager scope BLOCKED** |
| BD-D01-FN-05 | Account Status & Token Version Management | ✅ Unblocked |
| BD-D01-FN-06 | Security & NFR Infrastructure | ✅ Unblocked |
| BD-D01-FN-07 | Demo Account Seeding | ✅ Unblocked |

**Functions BLOCKED from Code (require QA resolution):**
| Function | Blocked Scope | Depends On |
| --- | --- | --- |
| BD-D01-FN-04 (Manager AuthZ) | Manager "managed employees" data scope | QA-D01-21 Human answer |
| BD-D01-FN-04 (Manager AuthZ) | Manager request approval scope | QA-D01-22 Human answer |

---

## CORE Items Resolution Confirmation (per DD Review REVIEW-DD-D01-AUTH-001)

All 5 CORE NEED_HUMAN items have been resolved in DD artifacts v1.0:

| CORE Item | Check | Resolution | Artifact Updated |
| --- | --- | --- | --- |
| **C-01** | DD-12 | Inline UTF-8 validation in `AuthService.login()` — no custom annotation | DD-D01-AUTH-VAL §2 |
| **C-02** | DD-20/21/22 | Transaction boundaries: `READ_COMMITTED`, `@Transactional(noRollbackFor={BadCredentialsException.class, LockedException.class})` — failed_count/lockout/audit **commit** on login failure | DD-D01-AUTH-SEQ §5 |
| **C-03** | DD-29 | Flyway folder: `backend/src/main/resources/db/migration/d01/` | DD-D01-AUTH-MIG metadata |
| **C-04** | DD-46 | Exception hierarchy: `HrmException` base → 7 subtypes (ValidationException, BadCredentialsException, LockedException, AccessDeniedException, TokenInvalidException, NotFoundException, ConflictException, SystemException) | DD-D01-AUTH-VAL §7 |
| **C-05** | DD-58 | Creator Self-check signed on **all 7 artifacts** (PHASE-DD-17 complete) | All 7 DD files |

---

## PENDING Items Accepted (per MVP Standard Phased Approval)

The following 6 items remain PENDING and are accepted per Standard — they do not block Code for unblocked scope:

| Item | Check | Reason |
| --- | --- | --- |
| **P-01** | DD-03 | Current method signatures in Component Table sufficient for Code; detail can be refined during implementation |
| **P-02** | DD-14 | Hardcoded English messages acceptable for MVP; i18n can be added later without breaking changes |
| **P-03** | DD-17 | Manager AuthZ **BLOCKED** per QA-D01-21/22; default deny undefined access; Admin/Employee PASS |
| **P-04** | DD-32 | MapStruct vs manual mapping — decide at Code phase; no DD impact |
| **P-05** | DD-53 | Test seams interfaces — define at Code phase for unit testing |
| **P-06** | DD-57 | Coding standard compliance — verify at Code Review gate, not DD |

---

## QA Decisions Incorporated

| Q&A ID | Decision | Incorporated In |
| --- | --- | --- |
| QA-D01-23 | **APPROVE Option A** — Unknown email: log LOGIN_FAILED only, no counter; existing accounts: 5 attempts/15min → 15min lockout | DD-D01-AUTH-VAL, DD-D01-AUTH-SEQ, DD-D01-AUTH-SEC, DD-D01-AUTH-MIG |
| QA-D01-21 | **PENDING** — Manager "managed employees" definition deferred | DD-D01-AUTH-COMP, DD-D01-AUTH-SEC, DD-D01-AUTH-SEQ (Manager scope BLOCKED) |
| QA-D01-22 | **PENDING** — Manager request approval scope deferred | DD-D01-AUTH-COMP, DD-D01-AUTH-SEC, DD-D01-AUTH-SEQ (Manager scope BLOCKED) |

---

## Contract Compliance

This record satisfies the Human Approval Contract (MVP Standard) 7-field requirement:

- ✅ All 7 fields present and not "Pending"
- ✅ Decision is explicit **APPROVE** (not Request Changes / Reject)
- ✅ Timestamp contains real date + timezone (2026-12-12 Asia/Tokyo)
- ✅ Review Link points to existing file: ai/reviews/dd-d01-auth-review.md
- ✅ Stage/Scope matches "Design Review + Human Approval" keyword for gate_type='design'
- ✅ Exact Version / Scope clearly identifies DD-D01-AUTH v1.0 and which functions are approved vs blocked
- ✅ CORE items (5) resolved and evidenced; PENDING items (6) explicitly accepted per Standard

---

## Downstream Gates Still Requiring Separate Human Approval

1. **Code/Test Review + Human Approval** → enables Test
2. **CI/CD Review + Human Approval** → enables Deployment

---

## DD Review Reference

AI Review: REVIEW-DD-D01-AUTH-001 (ai/reviews/dd-d01-auth-review.md)
- Result: **NEED_HUMAN** — 52/58 PASS, 11 NEED_HUMAN (5 CORE resolved, 6 PENDING accepted)
- Human Approval granted for unblocked scope per M7.2 Design Approval & Coding MVP decision