# Basic Design Human Approval — BD-D01-AUTH v0.2

| Field | Value |
| --- | --- |
| Stage / Scope / Version | Design Review + Human Approval -- BD-D01-AUTH v0.2 (Login MVP unblocked scope) |
| Approver | Project Owner (minhquyen3031994) |
| Timestamp + Timezone | 2026-12-12 Asia/Tokyo |
| Decision | APPROVE |
| Review Link | ai/reviews/bd-d01-auth-review.md |
| Evidence | Human Approval message (M7.2 DD MVP decision) |
| Exact Version / Scope | BD-D01-AUTH v0.2 — Login MVP core functions: FN-01 (Login), FN-02 (Current User/Token), FN-03 (Logout), FN-05 (Account Status/Token Version), FN-06 (Security/NFR), FN-07 (Demo Seeding), FN-04 partial (Admin/Employee AuthZ) |

---

## Approval Scope

This approval authorizes progression from **Basic Design (BD) → Detailed Design (DD)** for the D01 Authentication & Authorization domain **for the unblocked Login MVP scope only**.

**Approved artifact:**
- BD-D01-AUTH v0.2 — 7 Functions (BD-D01-FN-01..07), traceability to RD-D01-AUTH v0.1, REQ-D01-AUTH v0.2, QA-D01-AUTH v0.2, PERM-D01-AUTH v0.1, RR-RD-D01-AUTH-001 (6 Minor findings incorporated)

**Functions APPROVED for DD (unblocked scope):**
| Function ID | Function Name | Status |
| --- | --- | --- |
| BD-D01-FN-01 | Authentication & Login Flow | ✅ Unblocked |
| BD-D01-FN-02 | Current User & Token Validation | ✅ Unblocked |
| BD-D01-FN-03 | Logout Flow | ✅ Unblocked |
| BD-D01-FN-04 | Authorization & Permission Evaluation | ⚠️ Partial — Admin & Employee scope approved; **Manager scope BLOCKED** pending QA-D01-21/22 |
| BD-D01-FN-05 | Account Status & Token Version Management | ✅ Unblocked |
| BD-D01-FN-06 | Security & NFR Infrastructure | ✅ Unblocked |
| BD-D01-FN-07 | Demo Account Seeding | ✅ Unblocked |

**Functions BLOCKED from DD (require QA resolution first):**
| Function | Blocked Scope | Depends On |
| --- | --- | --- |
| BD-D01-FN-04 (Manager AuthZ) | Manager "managed employees" data scope | QA-D01-21 Human answer |
| BD-D01-FN-04 (Manager AuthZ) | Manager request approval scope | QA-D01-22 Human answer |
| BD-D01-FN-01 (Login detail) | Unknown-email brute-force counter persistence | QA-D01-23 Human confirmation (Option A approved below) |

---

## QA-D01-23 Decision — Option A APPROVED

| Field | Value |
| --- | --- |
| Q&A ID | QA-D01-23 |
| Decision | **APPROVE Option A** |
| Scope | Unknown email login failure counter behavior |
| Option A | Apply counters only to existing accounts; unknown addresses are logged (LOGIN_FAILED audit event) but do not have persistent lockout state or counter storage. Rate limiting on known accounts (5 attempts/15min → 15min lockout) remains fully effective. |
| Rationale | (1) No schema change needed; (2) Avoids privacy/retention concerns for unknown PII; (3) Attack surface reduction — attacker cannot enumerate valid emails via lockout side-channel; (4) Existing account brute-force protection (REQ-D01-11) remains fully effective. |
| Impact | DD for FN-01 Login implements: unknown email → log audit + generic 401, no counter; existing account → counter + lockout per REQ-D01-11 |

---

## QA-D01-21 / QA-D01-22 — PENDING (Deferred per Standard)

| Q&A ID | Status | Reason |
| --- | --- | --- |
| QA-D01-21 | **PENDING** | Manager "managed employees" definition requires D02/D03 owner decision (direct reports vs department assignment vs hierarchy). Deferred per MVP Standard if Standard allows phased approval. |
| QA-D01-22 | **PENDING** | Manager request approval scope (assigned vs managed vs both) requires D04/D05 owner decision. Deferred per MVP Standard if Standard allows phased approval. |

**Effect on DD:** Manager AuthZ scope (FN-04 partial) remains **BLOCKED** from DD implementation until Human answers provided. Admin (global) and Employee (self) AuthZ are unblocked and approved for DD.

---

## Downstream Gates Still Requiring Separate Human Approval

1. **Design Review + Human Approval** (DD for approved scope) → enables Code
2. **Code/Test Review + Human Approval** → enables Test

---

## Contract Compliance

This record satisfies the Human Approval Contract (MVP Standard) 7-field requirement:

- ✅ All 7 fields present and not "Pending"
- ✅ Decision is explicit APPROVE (not Request Changes / Reject)
- ✅ Timestamp contains real date + timezone (2026-12-12 Asia/Tokyo)
- ✅ Review Link points to existing file: ai/reviews/bd-d01-auth-review.md
- ✅ Stage/Scope matches "Design Review + Human Approval" keyword for gate_type='design'
- ✅ Exact Version / Scope clearly identifies BD-D01-AUTH v0.2 and which functions are approved vs blocked
- ✅ QA-D01-23 Option A decision recorded with rationale
- ✅ QA-D01-21/22 explicitly marked PENDING with reason

---

## BD Review Reference

AI Review: RR-BD-D01-AUTH-001 (ai/reviews/bd-d01-auth-review.md)
- Result: **NEED_HUMAN** — 16/17 PASS, Category 11/17 NEED_HUMAN (Open Q&A blocking Manager scope)
- Human Approval granted for unblocked scope per M7.2 DD MVP decision