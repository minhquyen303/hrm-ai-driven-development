# Q&A — D01 Authentication Login

| Metadata | Giá trị |
| --- | --- |
| Document ID | QA-D01-AUTH-LOGIN |
| Version | 0.1 |
| Status | Draft |
| Related Documents | REQ-D01-AUTH-LOGIN v0.1 |
| Domain / Scope | D01 Authentication & Authorization — Login Function |
| Owner / Updated | AI Assistant / 2026-12-06 10:00 UTC+7 |

> Pilot test artifact for template validation.

## 1. Context & Source

| Trường | Giá trị |
| --- | --- |
| Requirement Document | REQ-D01-AUTH-LOGIN v0.1 |
| Trigger | Tạo Q&A mới cho Login function |
| Scope | REQ-D01-01, REQ-D01-11, REQ-D01-13 |

## 2. Q&A Log

| Q&A ID | Câu hỏi / Quyết định cần | Context / Background | Affected Req/AC IDs | Người trả lời / Vai trò | Trạng thái | Câu trả lời / Quyết định | Evidence / Link | Ngày quyết định |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| QA-D01-01 | Password hash algorithm? | Security requirement | REQ-D01-01 | Security Architect | Answered | BCrypt cost=12 | DEC-102 | 2026-01-15 |
| QA-D01-02 | JWT algorithm, TTL, refresh token? | Token security | REQ-D01-01 | Security Architect | Answered | HS256, 30min, no refresh | DEC-103 | 2026-01-15 |
| QA-D01-03 | Brute-force threshold? | Attack prevention | REQ-D01-11 | Product Owner | Answered | 5 fails/15min → 15min lockout | DEC-106 | 2026-01-15 |
| QA-D01-23 | Unknown email login failure counter: only existing accounts? unknown emails also locked? storage? | BR-D01-01, AC-D01-03 | REQ-D01-01, AC-D01-03 | Security Architect | Open | Chưa quyết định | QA-D01-AUTH-BD v0.1 | - |

### 2.1 Resolved Questions (Approved)
| Q&A ID | Câu hỏi | Quyết định | Affected IDs | Evidence |
| --- | --- | --- | --- | --- |
| QA-D01-01 | Password hash algorithm? | BCrypt cost=12 | REQ-D01-01 | DEC-102 |
| QA-D01-02 | JWT algorithm, TTL, refresh token? | HS256, 30min, no refresh | REQ-D01-01 | DEC-103 |
| QA-D01-03 | Brute-force threshold? | 5 fails/15min → 15min lockout | REQ-D01-11 | DEC-106 |

### 2.2 Open / Blocking Questions
| Q&A ID | Câu hỏi | Affected IDs | Blocker cho | Owner / Due Date |
| --- | --- | --- | --- | --- |
| QA-D01-23 | Unknown email login failure counter | REQ-D01-01, AC-D01-03, BR-D01-01 | DD, Code implementation | Security Architect / 2026-12-15 |

## 3. Impact on Downstream Artifacts

| Q&A ID | Requirement thay đổi | RD Impact | BD Impact | DD Impact | Test Impact |
| --- | --- | --- | --- | --- | --- |
| QA-D01-01 | No | No | No | Yes (hash config) | No |
| QA-D01-02 | No | No | No | Yes (JWT config) | No |
| QA-D01-03 | No | No | No | Yes (lockout logic) | Yes (test lockout) |
| QA-D01-23 | Yes (BR-D01-01) | Yes (AC-D01-03) | Yes (BD-FN-01) | Yes (brute-force impl) | Yes (test unknown email) |

## 4. Traceability Summary

| Q&A ID | Requirement ID | RD / AC ID | BD ID | DD / API ID | Decision Status |
| --- | --- | --- | --- | --- | --- |
| QA-D01-01 | REQ-D01-01 | RD-D01-AC-01 | BD-D01-FN-01 | DD-D01-01 | Answered |
| QA-D01-02 | REQ-D01-01 | RD-D01-AC-01 | BD-D01-FN-01 | DD-D01-01 | Answered |
| QA-D01-03 | REQ-D01-11 | RD-D01-AC-11 | BD-D01-FN-01 | DD-D01-01 | Answered |
| QA-D01-23 | REQ-D01-01 | RD-D01-AC-03 | BD-D01-FN-01 | DD-D01-01 | Open |

## 5. Review & Human Approval Record

### 5.1 AI Review
| Review ID / Version | Result | Findings | Independent Reviewer / Date |
| --- | --- | --- | --- |
| Pending | Pending | - | - |

### 5.2 Human Approval
| Decision | Approver | Timestamp + Timezone | Exact Version/Scope | Evidence |
| --- | --- | --- | --- | --- |
| Pending | Unassigned | Pending | v0.1 / Login Q&A | Pending |