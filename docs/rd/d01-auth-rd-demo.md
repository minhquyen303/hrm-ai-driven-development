# Requirement Definition - D01 Authentication and Authorization Demo

| Metadata | Value |
| --- | --- |
| Document ID | RD-D01-AUTH-DEMO |
| Version | 0.1 |
| Status | Approved |
| Source | REQ-D01-AUTH v0.2, QA-D01-AUTH v0.2, PERM-D01-AUTH v0.1; approval evidence and revisions below |
| Related Documents | [Generation Prompt](../../standards/rd/generation-prompt.md), [RD Output Template](../../standards/rd/templates.md), [Requirement](../requirements/d01-auth-requirement.md), [Q&A](../qa/d01-auth-qa.md), [Permission Matrix](../design/permission-matrix-d01.md) |
| Domain / Scope | D01 Authentication and Authorization; isolated generation demo, no official RD replacement |
| Owner / Updated | Codex / 2026-12-10 Asia/Tokyo |

## 1. Overview and Sources

Business objective: allow legitimate HRM users to sign in, access only authorized business functions/data, view their own account information and sign out. Account information persists; authentication and audit requirements follow approved D01 sources.

### 1.1 Input blocker resolution and evidence

No separately named REQ-CONFIRMED artifact was found. This demo uses the existing consolidated Confirmed requirements in REQ-D01-AUTH v0.2, all 27 entries marked Confirmed, together with its approved Q&A/PERM. The current user explicitly permits the existing bundle for Standard testing. This is a demo input equivalence, not creation or approval of an Analysis artifact. Actual source approvals are recorded below; no business approval is inferred from permission to run the demo.

RR-D01-AUTH-001 contains stale initial FAIL/Pending text. Its section 8 explicitly marks B1 (REQ/Q&A approval) and B2 (PERM) RESOLVED; its Verdict explicitly states PASS - READY FOR RD with no required actions. Current REQ/Q&A/PERM records corroborate those resolutions. The later trailing Evidence Summary still repeats Draft/Pending; it is inconsistent with those explicit resolutions. This demo cites the resolved-blocker table, final Verdict and artifact approval records, preserving the report unchanged. It does not claim a new independent review or external verification of the original conversation.

| Source Artifact | Version | Recorded Review / Human Approval Evidence | Applied Scope |
| --- | --- | --- | --- |
| [REQ-D01-AUTH](../requirements/d01-auth-requirement.md) | 0.2 | RR-D01-AUTH-001; Approve, Project Owner minhquyen3031994, 2026-12-06 Asia/Tokyo, full 27 requirements/NFR/dependencies; final approval table | Entire approved D01 demo scope |
| [QA-D01-AUTH](../qa/d01-auth-qa.md) | 0.2 | Same review; Approve, same owner/date/timezone, all 20 Confirmed Q&A and decisions; final approval table | QA-D01-01 through QA-D01-20 |
| [PERM-D01-AUTH](../design/permission-matrix-d01.md) | 0.1 | RR-D01-AUTH-001; Approve, same owner/date/timezone, full matrix; section 14 | Authorization intent, not additional business feature implementation |
| [RR-D01-AUTH-001](../qa/d01-auth-qa-review-report.md) | Target REQ/Q&A 0.2; PERM 0.1 | Section 8 B1/B2 RESOLVED; Verdict PASS - READY FOR RD. Initial FAIL and trailing Pending are retained source inconsistencies | Existing gate-resolution evidence; not a review of this demo |

Exact source snapshots (SHA-256):

- `docs/requirements/d01-auth-requirement.md`: `56cd1e8b1dc8e87c1179182f24a594d9eed4d66c681be86b8394abb89196e23f`.
- `docs/qa/d01-auth-qa.md`: `759620f5b5b40e88f8f42645923fc7bd4a4089f5b930327e1ac21f916f492524`.
- `docs/design/permission-matrix-d01.md`: `13c6eb60023b0b077ccd6c5b3e71bac338af90e014ba0ee4c779760ab5cb57c0`.
- `docs/qa/d01-auth-qa-review-report.md`: `af364d89bc2622d08b892fc19304c7302f6b4980f870326b61de086f28df317c`.

| In Scope | Out of Scope | Exclusion Reason / Source |
| --- | --- | --- |
| Login, role/scope protection, logout, current account information, persistent accounts, demo provisioning, audit and approved security constraints | Self-registration/admin account creation, forgot/reset/change password, MFA, SSO, refresh/JWKS/automatic key rotation, ABAC and detailed/concurrent session management | Explicit D01 MVP exclusions; REQ scope, REQ-D01-25-27; QA-D01-02,06-07,18-20 |
| Authorization intent referring to existing resource permissions | Implementing Employee/Department/Position/Request CRUD, audit browsing/export or additional account-management features merely because PERM lists them | D01 source scope defines this demo; cross-domain behavior and permission references do not add feature scope |

| Confirmed Q&A | Decision Applied | RD Sections |
| --- | --- | --- |
| QA-D01-01-07 | Password protection/policy, token lifetime, lockout, transport, audit and token validity | 2-8 |
| QA-D01-08-10 | Single role, permissions/data scope, current user information | 2-7 |
| QA-D01-11-14 | Account information, optional Employee link, Organization relationship and demo accounts | 2,5,8-9 |
| QA-D01-15-17 | Public vs protected functions, backend scope enforcement and logout | 2-7 |
| QA-D01-18-20 | Explicit exclusions | 1,8,10 |

| Blocking Issue / Q&A | Missing Decision | Affected Scope / Disposition |
| --- | --- | --- |
| None identified within the sourced CORE behavior | No new business answer introduced | Demo generation may proceed; review/approval of this RD remain Pending |
| Source report inconsistency and absent separate Confirmed artifact | Documentary limitation explained above | Preserved transparently for FCC checks; no source edits or fabricated approvals |

## 2. Use Cases

All UC IDs below are local to this isolated RD-D01-AUTH-DEMO; they do not rename or supersede IDs in the official RD. Each references original REQ IDs. AC/BR IDs carrying DEMO are likewise local identifiers; upstream NFR IDs are retained.

### UC-DEMO-D01-01 - Sign in

| Field | Description |
| --- | --- |
| UC ID / RD ID | UC-DEMO-D01-01 / RD-D01-AUTH-DEMO |
| Purpose | Sign in |
| Actor / Trigger | Account holder / Submit email and password |
| Preconditions | An existing provisioned account; no registration is performed. |
| Main Flow | 1. User supplies email/password.<br>2. System evaluates account credentials, account status and lockout conditions.<br>3. On success, issue access token with the approved lifetime, reset failed-login counter and record Login Success. |
| Alternative Flows | A1: A later successful login resets the failed-login counter. |
| Exception Flows | E1: Incorrect credentials do not authenticate; record Login Failed.<br>E2: Login is temporarily locked after the approved failure threshold; no successful authentication while locked.<br>E3: INACTIVE accounts cannot obtain authenticated access. |
| Functional Requirements | REQ-D01-01,09,10,11,13,15,17 (each suffix refers to the original REQ ID) |
| Business Rules | BR-DEMO-D01-01-04; section 7 |
| Logical Data | Account credentials and authentication state; section 5 |
| Authorization | Login is public; approved role is retained, never chosen by the request. |
| Postconditions | Success: valid authenticated access; failure: no authenticated access; lockout/counter state reflects approved rules. |
| Acceptance Criteria | AC-DEMO-D01-01-04,16-18; section 3 |
| Sources | QA-D01-01-03,05,07,09; REQ IDs above |

### UC-DEMO-D01-02 - Protect business access

| Field | Description |
| --- | --- |
| UC ID / RD ID | UC-DEMO-D01-02 / RD-D01-AUTH-DEMO |
| Purpose | Protect business access |
| Actor / Trigger | Caller / authenticated account holder / Attempt a business operation |
| Preconditions | A business function is requested; authentication/authorization requirements apply. |
| Main Flow | 1. System checks authentication validity, account status and token version.<br>2. For an authenticated caller, evaluate the existing role/action permission and data scope.<br>3. Permit only authorized business access; backend enforces the decision. |
| Alternative Flows | A1: Login and health access remain public; health reveals no sensitive information. |
| Exception Flows | E1: Unauthenticated, expired or otherwise invalid authentication cannot access business functions.<br>E2: A forbidden action or out-of-scope resource is denied.<br>E3: Tokens issued before account disable are invalidated through the approved token-version rule. |
| Functional Requirements | REQ-D01-02,03,04,10,12,14,16,17,23,24 (each suffix refers to the original REQ ID) |
| Business Rules | BR-DEMO-D01-02,05,06; section 7 |
| Logical Data | Account role/status/token validity; cross-domain scope references, section 5 |
| Authorization | PERM-D01-AUTH; Admin all, Manager managed, Employee self; default deny. |
| Postconditions | Allowed calls remain inside authorized scope; denied calls do not grant the requested access. |
| Acceptance Criteria | AC-DEMO-D01-05-08,17; section 3 |
| Sources | QA-D01-02,04,06,08-09,15-16; REQ IDs above |

### UC-DEMO-D01-03 - Sign out

| Field | Description |
| --- | --- |
| UC ID / RD ID | UC-DEMO-D01-03 / RD-D01-AUTH-DEMO |
| Purpose | Sign out |
| Actor / Trigger | Authenticated account holder / Choose logout |
| Preconditions | User holds authenticated client access. |
| Main Flow | 1. Client requests logout audit recording.<br>2. System records Logout.<br>3. Client clears its token and returns to Login. |
| Alternative Flows | A1: The previously issued token is not blacklisted and may remain usable until expiry while the account/token version remain valid. |
| Exception Flows | E1: Subsequent client access without a token cannot use protected functions. Audit-service failure/retry behavior is not invented. |
| Functional Requirements | REQ-D01-05,13,14 (each suffix refers to the original REQ ID) |
| Business Rules | BR-DEMO-D01-03,06; section 7 |
| Logical Data | Client token and audit event, section 5 |
| Authorization | All three authenticated roles may sign out; PERM section 8. |
| Postconditions | Client token cleared and Login shown; no claim of server-side token revocation on logout. |
| Acceptance Criteria | AC-DEMO-D01-09-10,18; section 3 |
| Sources | QA-D01-05-06,17; REQ IDs above |

### UC-DEMO-D01-04 - Read current account information

| Field | Description |
| --- | --- |
| UC ID / RD ID | UC-DEMO-D01-04 / RD-D01-AUTH-DEMO |
| Purpose | Read current account information |
| Actor / Trigger | Authenticated account holder / Request own current information |
| Preconditions | Account has valid authenticated access. |
| Main Flow | 1. Validate authenticated access.<br>2. Identify the calling account.<br>3. Return accountId, email, role, status and nullable employeeId for that account. |
| Alternative Flows | A1: An account not linked to an Employee returns employeeId as null. |
| Exception Flows | E1: Invalid authenticated access is denied under UC-DEMO-D01-02. |
| Functional Requirements | REQ-D01-06,18,20 (each suffix refers to the original REQ ID) |
| Business Rules | BR-DEMO-D01-05,07; section 7 |
| Logical Data | Account and optional Employee reference, section 5 |
| Authorization | All three roles, own account only; PERM section 7 Read Own. |
| Postconditions | Only the current account information is returned; no detailed employee/department profile is added. |
| Acceptance Criteria | AC-DEMO-D01-11-12; section 3 |
| Sources | QA-D01-06,10,12; REQ IDs above |

### UC-DEMO-D01-05 - Retain account information and validity

| Field | Description |
| --- | --- |
| UC ID / RD ID | UC-DEMO-D01-05 / RD-D01-AUTH-DEMO |
| Purpose | Retain account information and validity |
| Actor / Trigger | System / Store/use provisioned account information or validate access |
| Preconditions | Account information exists or is provisioned under UC-DEMO-D01-06. |
| Main Flow | 1. Retain the approved logical account information persistently.<br>2. Use unique case-insensitive email, one role and ACTIVE/INACTIVE status.<br>3. Check account status/token version whenever authenticating; on account disable, increase token version to invalidate old tokens. |
| Alternative Flows | A1: Account may exist independently of Employee; no direct Account-to-Department relationship. |
| Exception Flows | E1: Old-token access after disable is denied; detailed account administration workflow is outside this demo. |
| Functional Requirements | REQ-D01-07,09,14,17,19,20,21 (each suffix refers to the original REQ ID) |
| Business Rules | BR-DEMO-D01-01,05,07; section 7 |
| Logical Data | Account owned by D01; optional Employee relationship; section 5 |
| Authorization | No new account-administration permissions; access checks follow UC-DEMO-D01-02. |
| Postconditions | Approved account facts persist; invalid account/token state cannot authenticate. |
| Acceptance Criteria | AC-DEMO-D01-08,12-13,16; section 3 |
| Sources | QA-D01-01,06,09,11-13; REQ IDs above |

### UC-DEMO-D01-06 - Provide local/test demo accounts

| Field | Description |
| --- | --- |
| UC ID / RD ID | UC-DEMO-D01-06 / RD-D01-AUTH-DEMO |
| Purpose | Provide local/test demo accounts |
| Actor / Trigger | Authorized local/test provisioning process / Run the separate demo seeding process |
| Preconditions | Local/test environment; passwords supplied through environment variables. |
| Main Flow | 1. Obtain demo passwords from environment variables without printing them.<br>2. Provision three demo accounts, one per approved role, through a separate seed process.<br>3. Protect stored passwords according to the approved requirement. |
| Alternative Flows | A1: Production has no automatic demo seeding. |
| Exception Flows | E1: Behavior for missing environment variables is not specified here; no fallback password is invented. |
| Functional Requirements | REQ-D01-08,09,15,22 (each suffix refers to the original REQ ID) |
| Business Rules | BR-DEMO-D01-01,08; section 7 |
| Logical Data | Synthetic Account information only; section 5 |
| Authorization | Environment-limited provisioning; not an end-user registration function. |
| Postconditions | Three synthetic local/test accounts represent ADMIN, MANAGER and EMPLOYEE; no automatic production seed. |
| Acceptance Criteria | AC-DEMO-D01-14-16; section 3 |
| Sources | QA-D01-01,07,14,19; REQ IDs above |

## 3. Acceptance Criteria

These new local demo AC IDs specify already approved behavior; no upstream AC IDs exist in REQ-D01-AUTH v0.2 to replace. UC references use the suffix of UC-DEMO-D01; all belong to RD-D01-AUTH-DEMO.

| AC ID | UC | Source REQ / Q&A | Coverage | Given / When / Then or Measurable Criterion |
| --- | --- | --- | --- | --- |
| AC-DEMO-D01-01 | 01 | REQ-D01-01,09 / QA-01 | Happy path | Given a valid, ACTIVE, non-locked provisioned account, when correct email/password are supplied, then authentication succeeds and Login Success is recorded. |
| AC-DEMO-D01-02 | 01,02 | REQ-D01-10 / QA-02 | Boundary | Given successful login, when an access token is issued, then its lifetime is 30 minutes; no refresh token is issued; expired tokens cannot grant business access. |
| AC-DEMO-D01-03 | 01 | REQ-D01-11 / QA-03 | Exception / boundary / state | Given unsuccessful logins for an email, when five consecutive failures occur within 15 minutes, then login for that email is locked for 15 minutes. |
| AC-DEMO-D01-04 | 01 | REQ-D01-11,13 / QA-03,05 | State / exception | Given eligible successful login, when authentication succeeds, then the failed-login counter resets; unsuccessful login records Login Failed and does not authenticate. |
| AC-DEMO-D01-05 | 02 | REQ-D01-03,23 / QA-15 | Authorization | Given no valid authentication, when a business function is requested, then access is denied; login and non-sensitive health access remain public. |
| AC-DEMO-D01-06 | 02 | REQ-D01-04,16,24 / QA-08,16 | Authorization | Given a role/action not permitted by the approved PERM, when access is attempted, then backend denies it; unspecified permissions default to deny. |
| AC-DEMO-D01-07 | 02 | REQ-D01-24 / QA-16 | Authorization / scope boundary | Given a Manager or Employee, when managed-scope or self-scope access is evaluated, then data outside the corresponding approved scope cannot be accessed; Admin has the approved company-wide scope. |
| AC-DEMO-D01-08 | 02,05 | REQ-D01-14 / QA-06 | State transition | Given an issued token, when its account is disabled and token version increases, then subsequent authentication with the old token fails; status/token version are checked on every authentication. |
| AC-DEMO-D01-09 | 03 | REQ-D01-05,13 / QA-05,17 | Happy path / state | Given a signed-in client, when logout completes, then Logout is recorded, client token is cleared and Login is shown. |
| AC-DEMO-D01-10 | 03 | REQ-D01-14 / QA-06,17 | Boundary | Given a token previously issued to an otherwise valid account, when client logout occurs, then it is not blacklisted solely by logout and may remain usable until expiry. |
| AC-DEMO-D01-11 | 04 | REQ-D01-06,18 / QA-10 | Happy path / authorization | Given valid authentication, when current account information is read, then accountId, email, role, status and employeeId belong to the caller; no full employee/department profile is included. |
| AC-DEMO-D01-12 | 04,05 | REQ-D01-20 / QA-12 | Boundary | Given an account without Employee linkage, when current information is read, then employeeId is null; creating an Employee does not automatically create an Account. |
| AC-DEMO-D01-13 | 05 | REQ-D01-07,19 / QA-11 | Data constraint | Given retained account information, when persistent account facts are inspected, then email is unique without case sensitivity, role is exactly ADMIN/MANAGER/EMPLOYEE, and status is ACTIVE/INACTIVE. |
| AC-DEMO-D01-14 | 06 | REQ-D01-08,22 / QA-14 | Happy path | Given local/test provisioning with passwords supplied via environment variables, when the separate seed process runs, then three synthetic accounts represent the three roles. |
| AC-DEMO-D01-15 | 06 | REQ-D01-22 / QA-14 | Environment boundary | Given production, when ordinary runtime starts, then demo accounts are not automatically seeded. |
| AC-DEMO-D01-16 | 01,05,06 | REQ-D01-09,15 / QA-01,07 | Security / boundary | Stored passwords are never plaintext and use BCrypt cost 12; password policy is at least 12 characters and at most 72 UTF-8 bytes, with no required complexity, expiry or history. |
| AC-DEMO-D01-17 | 01,02 | REQ-D01-12 / QA-04 | Security | Production access requires HTTPS; local HTTP is allowed; client JWT is held in memory and sent as Bearer, not cookie; allowed origins are configured and CSP trusts configured resources. |
| AC-DEMO-D01-18 | 01,03 | REQ-D01-13 / QA-05 | Audit | Login Success, Login Failed and Logout record time and account ID when identifiable; application-log retention is 30 days; passwords and JWT are excluded. |

Coverage: happy path AC-01/09/11/14; business validation/boundary AC-02/03/12/13/15/16; exception AC-03/04/05; authorization AC-05/06/07/11; state AC-03/04/08/09. Apply relevant criteria per UC rather than inventing a lifecycle for read-only UC-04 or an unapproved provisioning-error contract. Unspecified technical validation/errors remain outside RD design scope.

## 4. Non-Functional Requirements

Original NFR IDs and approved values are preserved; technical choices below are existing constraints, not new designs.

| NFR ID | UC | Requirement / Confirmed Target | Verification Method | Source |
| --- | --- | --- | --- | --- |
| NFR-D01-01 | 01,05,06 | No plaintext passwords; BCrypt cost 12 | Later storage/configuration and login verification | REQ-09 / QA-01 |
| NFR-D01-02 | 01,02 | HS256 access token, 30 minutes, no refresh; signing key at least 256 bits supplied through environment variables, AWS Secrets Manager when applicable | Later token lifetime/security configuration verification | REQ-10 / QA-02 |
| NFR-D01-03 | 01 | Five consecutive failed logins in 15 minutes cause 15-minute per-email lockout; reset after successful login | Later timed failure/success scenarios | REQ-11 / QA-03 |
| NFR-D01-04 | 01,02 | Production HTTPS; local HTTP allowed; in-memory token/Bearer, configured origins and trusted-resource CSP | Later environment and access-policy verification; no origin list invented | REQ-12 / QA-04 |
| NFR-D01-05 | 01,03 | Three audit event types, time/account ID when known, 30-day application-log retention, no password/JWT | Later event/retention/redaction verification | REQ-13 / QA-05 |
| NFR-D01-06 | 02,03,05 | Client token clear on logout; no blacklist; status/token version checked each authentication; disable invalidates older versions | Later logout/disable access scenarios | REQ-14 / QA-06,17 |
| NFR-D01-07 | 01,06 | Minimum 12 characters, maximum 72 UTF-8 bytes; no complexity/expiry/history | Later policy-boundary verification | REQ-15 / QA-07 |

No response-time, throughput or availability target is invented. Verification methods are future checks, not runtime results of this generation task.

## 5. Logical Data Requirements

| Concept | Ownership | Logical Attributes | Relationships | Business Constraints / Lifecycle | Source |
| --- | --- | --- | --- | --- | --- |
| Account | D01 | Identifier; email String; protected password value; role Enum; status Enum; created/updated/last-login DateTime; failure count; failure-window start DateTime; lock-until DateTime; token version | Optional one-to-one Employee link; no direct Department link | Case-insensitive unique email; one role; ACTIVE/INACTIVE; persistence in PostgreSQL is an existing constraint | REQ-07,09,17,19-21 / QA-01,09,11-13 |
| Employee reference | D02; D01 read reference only | Employee identifier, optional account reference | Employee owns optional unique account relationship | Account can exist without Employee; no automatic account creation | REQ-20 / QA-12 |
| Department manager reference | D03 through D02 Employee | Manager Employee reference | Department references Employee, not Account | At most one Manager per department in demo; used by scope determination without designing a contract | REQ-21,24 / QA-13,16 |
| Client authentication / token validity | D01 authentication, client-held token | Expiry and token-version relationship to Account | Token subject identifies Account | Logout clears client token; disabled/expired/stale-version access invalid | REQ-10,14 / QA-02,06,17 |
| Audit event | D01 application log | Event type, time, account ID if identifiable | Optional identifiable Account | Login Success/Failed/Logout; 30 days; excludes password/JWT | REQ-13 / QA-05 |

No physical schema, field lengths, indexes or SQL is specified.

## 6. Authorization and State Requirements

| UC | Resource / Action | Role | Scope | Approved Source |
| --- | --- | --- | --- | --- |
| 01 | Authentication / Login | Account holder of any single role | Public login; no caller-selected role | PERM section 8; QA-09,15 |
| 02 | Business resource / permitted action | ADMIN | Approved company-wide administrative scope | PERM sections 3-10; QA-08,16 |
| 02 | Business resource / permitted action | MANAGER | Managed employees/requests; personal business rights as permitted | Same PERM; QA-08,16 |
| 02 | Business resource / permitted action | EMPLOYEE | Self only, where action is permitted | Same PERM; QA-08,16 |
| 03 | Authentication / Logout | All three roles | Current authenticated client | PERM section 8; QA-17 |
| 04 | Account / Read Own | All three roles | Own account | PERM section 7; QA-10 |
| 05 | Account validity checks | System | Account being authenticated; not a new administration use case | QA-06,11 |
| 06 | Demo provisioning | Authorized local/test process | Local/test only; no public account creation | QA-14,19 |

Backend enforcement and default deny apply. Reference PERM rather than duplicating every cross-domain operation; this RD does not implement those resource functions.

| Concept / Values | Transition / Trigger | Authorization / Outcome | Source |
| --- | --- | --- | --- |
| Account ACTIVE / INACTIVE | Account becomes disabled | Admin Disable permission is referenced from PERM; increment token version and deny old authentication. Detailed administration flow not added | QA-06,11; PERM section 7 |
| Login unlocked / temporarily locked | Five failures within 15 minutes; lock for 15 minutes | System enforces per-email lock; successful eligible login resets failure counter | QA-03 |
| Client signed in / signed out | Logout | Current user clears client token and returns to Login; no blacklist | QA-06,17 |
| Issued token valid / expired or invalidated | 30-minute expiry, account invalidity or token-version mismatch | Protected access denied | QA-02,06 |

No re-enable workflow, role-change process or unconfirmed failure-window boundary algorithm is designed here.

## 7. Business Rules

| Local BR ID | Condition | Required Outcome | UC | Source |
| --- | --- | --- | --- | --- |
| BR-DEMO-D01-01 | Store/verify passwords | Apply approved password protection and policy; no plaintext | 01,05,06 | REQ-09,15 / QA-01,07 |
| BR-DEMO-D01-02 | Issue authentication token | Access validity 30 minutes; no refresh | 01,02 | REQ-10 / QA-02 |
| BR-DEMO-D01-03 | Repeated unsuccessful login | Per-email five/15-minute threshold, 15-minute lock | 01 | REQ-11 / QA-03 |
| BR-DEMO-D01-04 | Successful eligible login | Reset failure counter; record success | 01 | REQ-11,13 / QA-03,05 |
| BR-DEMO-D01-05 | Attempt protected operation | Valid account/token plus permitted single role and data scope; default deny | 02,04,05 | REQ-02-04,16-17,24 / QA-06,08-09,16; PERM |
| BR-DEMO-D01-06 | Logout or disable | Logout clears client token without blacklist; disable invalidates old token versions | 02,03,05 | REQ-14 / QA-06,17 |
| BR-DEMO-D01-07 | Read/use account facts | Own current account fields; optional Employee relationship; no direct Department link | 04,05 | REQ-18-21 / QA-10-13 |
| BR-DEMO-D01-08 | Provision demo accounts | Separate seed, three roles, env-supplied passwords, local/test only | 06 | REQ-08,22 / QA-14,19 |

## 8. Constraints and Assumptions

| ID | Statement | Type / Status | Source | Affected Scope |
| --- | --- | --- | --- | --- |
| CON-DEMO-01 | Preserve existing approved BCrypt/HS256/PostgreSQL/Bearer/HTTPS/security constraints; no design decision added | Confirmed constraint | REQ-07,09-12; QA-01-04 | UC-01,02,05,06 |
| CON-DEMO-02 | No registration/reset/MFA/refresh/ABAC or new administration/CRUD workflows | Confirmed scope boundary | Requirement scope; QA-02,18-20 | Entire demo |
| ASSUMPTION-DEMO-INPUT | Consolidated Confirmed rows in approved REQ plus approved Q&A/PERM serve as the demo input bundle; no standalone Confirmed Requirements artifact found | Explicit demo input equivalence under current task; no invented business approval | Section 1.1 and current user task | This demo only; no official Analysis/RD replacement |

Source observations OBS-01-05 do not authorize added requirements: retention remains the approved 30 days; automatic key rotation excluded; disable validity follows QA-06; environment-variable names and CORS-origin lists remain implementation/design choices. No new defaults or credentials are supplied.

Impact Analysis before creation: add only this isolated demo RD. Do not modify official RD, approved requirements/Q&A/PERM, Standards or software. Preserve source evidence and use existing business outcomes only. No API/schema/runtime/CI/CD change. If rejected, revise this demo under Human instruction, never auto-rollback upstream files.

## 9. Dependencies

| Dependency | Required Capability / Information | Business Impact | Source | Blocked Scope |
| --- | --- | --- | --- | --- |
| D02 Employee | Optional account-to-employee association and employee identity | Current account information may have employeeId null until linked | REQ-20 / QA-12 | No blocker for unlinked account login/current-user demo |
| D02/D03 | Approved managed-employee/request scope facts, Department manager reference | Scope-dependent operations require those facts; this RD specifies intent and designs no interface | REQ-21,24 / QA-13,16; PERM section 12 | Cross-domain implementation is outside this generation demo |
| Local/test provisioning | Synthetic accounts and environment-supplied passwords | Needed to exercise later login demo; no credentials generated here | REQ-08,22 / QA-14 | Runtime demo not executed |

## 10. Traceability Matrix

REQ/QA suffixes below refer to original REQ-D01/QA-D01 IDs; UC/AC/BR are local DEMO IDs. The complete matrix has exactly the ten columns of the S4.2 Output Template. Official downstream artifacts are deliberately not reused as evidence for this new demo revision.

| Requirement | Q&A | RD / AC | BD | DD / API | Code / Migration | Test Case | Execution Result | Review / Approval Evidence | Coverage / Gap |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| REQ-D01-01 | QA-D01-01,01-07 | RD-D01-AUTH-DEMO; UC-01; AC-01-04,16-18 | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not run | Source approvals section 1.1; RD review Pending | Mapped; review Pending |
| REQ-D01-02 | QA-D01-08-09 | RD-D01-AUTH-DEMO; UC-02; AC-06,13 | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not run | Source approvals section 1.1; RD review Pending | Mapped; review Pending |
| REQ-D01-03 | QA-D01-03,15 | RD-D01-AUTH-DEMO; UC-01-02; AC-03,05 | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not run | Source approvals section 1.1; RD review Pending | Mapped; review Pending |
| REQ-D01-04 | QA-D01-08,16 | RD-D01-AUTH-DEMO; UC-02; AC-06-08 | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not run | Source approvals section 1.1; RD review Pending | Mapped; review Pending |
| REQ-D01-05 | QA-D01-06,17 | RD-D01-AUTH-DEMO; UC-03; AC-09-10 | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not run | Source approvals section 1.1; RD review Pending | Mapped; review Pending |
| REQ-D01-06 | QA-D01-10 | RD-D01-AUTH-DEMO; UC-04; AC-11-12 | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not run | Source approvals section 1.1; RD review Pending | Mapped; review Pending |
| REQ-D01-07 | QA-D01-11-13 | RD-D01-AUTH-DEMO; UC-05; AC-13; section 5 | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not run | Source approvals section 1.1; RD review Pending | Mapped; review Pending |
| REQ-D01-08 | QA-D01-14 | RD-D01-AUTH-DEMO; UC-06; AC-14-15 | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not run | Source approvals section 1.1; RD review Pending | Mapped; review Pending |
| REQ-D01-09 | QA-D01-01 | RD-D01-AUTH-DEMO; UC-01,05,06; AC-16; NFR-01 | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not run | Source approvals section 1.1; RD review Pending | Mapped; review Pending |
| REQ-D01-10 | QA-D01-02 | RD-D01-AUTH-DEMO; UC-01-02; AC-02; NFR-02 | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not run | Source approvals section 1.1; RD review Pending | Mapped; review Pending |
| REQ-D01-11 | QA-D01-03 | RD-D01-AUTH-DEMO; UC-01; AC-03-04; NFR-03 | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not run | Source approvals section 1.1; RD review Pending | Mapped; review Pending |
| REQ-D01-12 | QA-D01-04 | RD-D01-AUTH-DEMO; UC-01-02; AC-17; NFR-04 | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not run | Source approvals section 1.1; RD review Pending | Mapped; review Pending |
| REQ-D01-13 | QA-D01-05 | RD-D01-AUTH-DEMO; UC-01,03; AC-18; NFR-05 | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not run | Source approvals section 1.1; RD review Pending | Mapped; review Pending |
| REQ-D01-14 | QA-D01-06,17 | RD-D01-AUTH-DEMO; UC-02,03,05; AC-08-10; NFR-06 | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not run | Source approvals section 1.1; RD review Pending | Mapped; review Pending |
| REQ-D01-15 | QA-D01-07 | RD-D01-AUTH-DEMO; UC-01,06; AC-16; NFR-07 | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not run | Source approvals section 1.1; RD review Pending | Mapped; review Pending |
| REQ-D01-16 | QA-D01-08 | RD-D01-AUTH-DEMO; UC-02; AC-06-07; section 6 | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not run | Source approvals section 1.1; RD review Pending | Mapped; review Pending |
| REQ-D01-17 | QA-D01-09 | RD-D01-AUTH-DEMO; UC-01,02,05; AC-13 | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not run | Source approvals section 1.1; RD review Pending | Mapped; review Pending |
| REQ-D01-18 | QA-D01-10 | RD-D01-AUTH-DEMO; UC-04; AC-11 | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not run | Source approvals section 1.1; RD review Pending | Mapped; review Pending |
| REQ-D01-19 | QA-D01-11 | RD-D01-AUTH-DEMO; UC-05; AC-13; section 5 | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not run | Source approvals section 1.1; RD review Pending | Mapped; review Pending |
| REQ-D01-20 | QA-D01-12 | RD-D01-AUTH-DEMO; UC-04,05; AC-12; sections 5,9 | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not run | Source approvals section 1.1; RD review Pending | Mapped; review Pending |
| REQ-D01-21 | QA-D01-13 | RD-D01-AUTH-DEMO; UC-05; sections 5,9 | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not run | Source approvals section 1.1; RD review Pending | Mapped; review Pending |
| REQ-D01-22 | QA-D01-14 | RD-D01-AUTH-DEMO; UC-06; AC-14-15 | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not run | Source approvals section 1.1; RD review Pending | Mapped; review Pending |
| REQ-D01-23 | QA-D01-15 | RD-D01-AUTH-DEMO; UC-02; AC-05 | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not run | Source approvals section 1.1; RD review Pending | Mapped; review Pending |
| REQ-D01-24 | QA-D01-16 | RD-D01-AUTH-DEMO; UC-02; AC-07; section 6 | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not run | Source approvals section 1.1; RD review Pending | Mapped; review Pending |
| REQ-D01-25 | QA-D01-18 | RD-D01-AUTH-DEMO; Sections 1,8: reset excluded | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not run | Source approvals section 1.1; RD review Pending | Explicit approved exclusion |
| REQ-D01-26 | QA-D01-19 | RD-D01-AUTH-DEMO; Sections 1,8: registration/admin creation excluded | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not run | Source approvals section 1.1; RD review Pending | Explicit approved exclusion |
| REQ-D01-27 | QA-D01-20 | RD-D01-AUTH-DEMO; Sections 1,8: MFA excluded | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not run | Source approvals section 1.1; RD review Pending | Explicit approved exclusion |

Every BR and NFR cites upstream sources in sections 4/7; every UC cites original REQ/Q&A; all 27 REQ entries map above including approved exclusions. No runtime success or independent-review result is claimed.

## 11. Review and Human Approval Record

### 11.1 AI Review

| Review ID / Target Revision | Result | Findings / Evidence | Independent Reviewer / Timestamp |
| --- | --- | --- | --- |
| Independent Review / RD-D01-AUTH-DEMO 0.1 | PASS (7/7) | 7/7 PASS; 0 MUST FIX; 3 Minor Findings deferred | Independent Reviewer / 2026-12-10 Asia/Tokyo |

Creator self-check scope: source records/resolution evidence, template sections, sourced CORE coverage, 10-column matrix, real file/readback and Git scope only. Actual command outcomes are reported in chat; no runtime test or gate approval is inferred.

### 11.2 Human Approval

| Decision | Approver | Timestamp + Timezone | Exact Version / Scope | Evidence |
| --- | --- | --- | --- | --- |
| APPROVE | Project Owner | 2026-12-10 Asia/Tokyo | RD-D01-AUTH-DEMO 0.1; isolated generation demo, no official RD replacement | User approval message confirming Independent Review PASS; artifact docs/rd/d01-auth-rd-demo.md; Version 0.1 retained; 3 Minor Findings accepted deferred |

RD Generation Demo v0.1 APPROVED. This demo remains an isolated artifact and does not replace the official RD. BD handoff not authorized from this demo.
