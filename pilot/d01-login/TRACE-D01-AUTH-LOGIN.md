# Traceability Matrix — D01 Authentication Login Pilot

| Metadata | Giá trị |
| --- | --- |
| Document ID | TRACE-D01-AUTH-LOGIN |
| Version | 0.1 |
| Status | Draft |
| Related Documents | All pilot artifacts |
| Domain / Scope | D01 Authentication & Authorization — Login Function |
| Owner / Updated | AI Assistant / 2026-12-06 10:00 UTC+7 |

> Pilot test artifact for template validation.

## 1. Phạm vi & Baseline

| Baseline Artifact | Version | Approval Date | Approver |
| --- | --- | --- | --- |
| REQ-D01-AUTH-LOGIN | 0.1 | Pilot | - |
| QA-D01-AUTH-LOGIN | 0.1 | Pilot | - |
| RD-D01-AUTH-LOGIN | 0.1 | Pilot | - |
| BD-D01-AUTH-LOGIN | 0.1 | Pilot | - |
| DD-D01-AUTH-LOGIN | 0.1 | Pilot | - |
| TC-D01-AUTH-LOGIN | 0.1 | Pilot | - |

## 2. Matrix

| Requirement | Q&A | RD / AC | BD | DD / API | Code File/Symbol / Migration | Test Case | Execution Result | Review / Approval Evidence | Coverage / Gap |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| REQ-D01-01 | QA-D01-01,02,23 | RD-D01-AC-01..07 | BD-D01-FN-01, RULE-01..04, SCR-01 | DD-D01-01..05, OpenAPI-D01-01 | `AuthController.login()`, `AuthService.authenticate()`, `JwtService.generate()`, `BruteForceService`, `AuditService` | TC-D01-01, TC-D01-03, TC-D01-06 | NOT RUN | Pending | Covered (except TC-D01-06 blocked) |
| REQ-D01-11 | QA-D01-03 | RD-D01-AC-11 | BD-D01-FN-01, RULE-01 | DD-D01-04 (BruteForceService) | `BruteForceService.checkAndRecord()` | TC-D01-02 | NOT RUN | Pending | Covered |
| REQ-D01-13 | - | RD-D01-AC-13 | BD-D01-FN-01 | DD-D01-05 (AuditService) | `AuditService.logLogin()` | TC-D01-01,02,04,06,07 | NOT RUN | Pending | Covered |
| REQ-D01-19 | QA-D01-11 | RD-D01-DATA-Account | BD-D01-DATA-01 | DD-D01-08, V1__create-account-table.sql | `Account.java`, `AccountJpaRepository.java` | TC-D01-05 | NOT RUN | Pending | Covered |
| REQ-D01-13 | QA-D01-05 | RD-D01-DATA-AuditLog | BD-D01-DATA-02 | DD-D01-09, V2__create-audit-log-table.sql | `AuditLog.java`, `AuditLogJpaRepository.java` | TC-D01-04 | NOT RUN | Pending | Covered |

## 3. Traceability Flow

```mermaid
flowchart LR
  REQ[REQ-D01-01,11,13,19] <--> RD[RD-D01-AC-01..13, DATA]
  RD <--> BD[BD-D01-FN-01, RULE-01..04, SCR-01, DATA-01..02]
  BD <--> DD[DD-D01-01..09, OpenAPI-D01-01]
  DD <--> CODE[AuthController, AuthService, JwtService, BruteForceService, AuditService, Account, AuditLog, Migrations V1,V2]
  CODE <--> TC[TC-D01-01..07]
  RD -. Expected Result .-> TC
  TC --> RUN[Execution Result]
  REQ -.-> QA[QA-D01-01,02,03,05,11,23]
  QA -.-> RD
```

## 4. Coverage Gaps & Change Impact

| Affected ID | Missing / Orphan Link | Gate Ảnh hưởng | Q&A / CR / Impact Analysis | Xử lý |
| --- | --- | --- | --- | --- |
| QA-D01-23 | Unknown email brute-force behavior undefined | DD, Code, Test | QA-D01-23 Open | Chờ Security Architect quyết định |
| TC-D01-06 | Test case blocked by QA-D01-23 | Test | QA-D01-23 | Không thể implement/test cho đến khi Q&A resolved |
| All Code | No implementation exists yet | Code Review | - | Cần implement theo DD |
| All Test | No execution yet | Test | - | Cần run sau khi code ready |

## 5. Bidirectional Traceability Check

| Check | Result | Evidence |
| --- | --- | --- |
| Mọi Requirement có ít nhất 1 AC | ✅ Pass | REQ-D01-01→AC-01..07, REQ-D01-11→AC-11, REQ-D01-13→AC-13, REQ-D01-19→DATA |
| Mọi AC có ít nhất 1 Test Case | ⚠️ Partial | AC-D01-03 (TC-D01-06 blocked), others covered |
| Mọi Test Case trace về AC + RD/BD/DD | ✅ Pass | TC-D01-01→AC-01, BD-FN-01, DD-01..03; TC-D01-02→AC-02,11, BD-FN-01, DD-04 |
| Mọi Code symbol trace về DD/BD | ✅ Pass (design-time) | DD maps each component to code symbol |
| Mọi Migration trace về DD | ✅ Pass | V1→DD-08, V2→DD-09 |
| Mọi Open Q&A có Affected IDs | ✅ Pass | QA-D01-23→REQ-D01-01, AC-D01-03, BD-RULE-01, DD-04, TC-D01-06 |
| Không có Orphan Artifact | ✅ Pass | All artifacts linked |

## 6. Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
| --- | --- | --- | --- | --- |
| Pending | Pending | Unassigned | Pending | Pending |