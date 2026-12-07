# Q&A Template — {{Title}}

| Metadata | Giá trị |
| --- | --- |
| Document ID | {{Document ID}} |
| Version | {{Version}} |
| Status | Draft |
| Related Documents | {{ID, link, version, approval evidence của nguồn Requirement}} |
| Domain / Scope | {{Domain và phạm vi Q&A}} |
| Owner / Updated | {{Người phụ trách / thời điểm + múi giờ}} |

> Template v2 — Pending Human Approval. Sao chép sang `docs/qa/`; thay thế placeholder. N/A cần lý do. Thiếu thông tin ghi Pending. Không dữ liệu thật hoặc secret. Template này **không** phê duyệt tài liệu sinh ra.

Áp dụng [Requirement Rules](../rules/requirement-rules.md), [Documentation Rules](../rules/documentation-rules.md), [Quality Gate - QA](../quality-gates.md#qa), [Project Rules](../rules/global/project-rules.md §GLOBAL-PROJ-06,08,09,10), [Review Rules](../rules/phases/review-rules.md §PHASE-REVIEW-05,07,08,10), [AI Governance Rules](../rules/global/ai-governance-rules.md §GLOBAL-AI-06,07), [Requirement Review Checklist](../checklists/requirement-review-checklist.md) và [Traceability Matrix](traceability-matrix-template.md) khi phù hợp.

## 1. Context & Source

| Trường | Giá trị |
| --- | --- |
| Requirement Document | {{ID, link, version, approval evidence}} |
| Trigger | {{Tạo Q&A mới / Re-review sau thay đổi / Clarification cho RD/BD}} |
| Scope | {{Requirement IDs / Feature areas được cover}} |

## 2. Q&A Log

Lặp cho mỗi câu hỏi. Giữ ID ổn định khi có thể (QA-D{domain}-{nn}).

| Q&A ID | Câu hỏi / Quyết định cần | Context / Background | Affected Req/AC IDs | Người trả lời / Vai trò | Trạng thái | Câu trả lời / Quyết định | Evidence / Link | Ngày quyết định |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| {{QA-xx}} | {{Câu hỏi rõ ràng, không giả định câu trả lời}} | {{Tại sao cần hỏi, constraint gì}} | {{REQ/AC IDs}} | {{Assigned}} | {{Open / Answered / Deferred}} | {{Trả lời có bằng chứng hoặc "Deferred to {phase}"}} | {{Link doc/comment}} | {{YYYY-MM-DD}} |

### 2.1 Resolved Questions (Approved)
| Q&A ID | Câu hỏi | Quyết định | Affected IDs | Evidence |
| --- | --- | --- | --- | --- |
| {{QA-xx}} | {{...}} | {{Confirmed value}} | {{IDs}} | {{Link}} |

### 2.2 Open / Blocking Questions
| Q&A ID | Câu hỏi | Affected IDs | Blocker cho | Owner / Due Date |
| --- | --- | --- | --- | --- |
| {{QA-xx}} | {{...}} | {{IDs}} | {{RD/BD/DD/Code}} | {{Assigned / YYYY-MM-DD}} |

### 2.3 Deferred Questions
| Q&A ID | Câu hỏi | Lý do defer | Target Phase | Owner |
| --- | --- | --- | --- | --- |
| {{QA-xx}} | {{...}} | {{Không ảnh hưởng MVP / cần research}} | {{Phase 2 / RD / BD}} | {{Assigned}} |

## 3. Impact on Downstream Artifacts

| Q&A ID | Requirement 변경 | RD Impact | BD Impact | DD Impact | Test Impact |
| --- | --- | --- | --- | --- | --- |
| {{QA-xx}} | {{Yes/No + detail}} | {{Yes/No + detail}} | {{Yes/No + detail}} | {{Yes/No + detail}} | {{Yes/No + detail}} |

## 4. Traceability Summary

| Q&A ID | Requirement ID | RD / AC ID | BD ID | DD / API ID | Decision Status |
| --- | --- | --- | --- | --- | --- |
| {{IDs}} | {{Reference}} | Pending / Not created | Pending / Not created | Pending / Not created | {{Open / Answered / Deferred}} |

## 5. Review & Human Approval Record

### 5.1 AI Review
| Review ID / Version | Result | Findings | Independent Reviewer / Date |
| --- | --- | --- | --- |
| {{Link / Pending}} | Pending | {{Link}} | {{Reviewer}} |

### 5.2 Human Approval
| Decision | Approver | Timestamp + Timezone | Exact Version/Scope | Evidence |
| --- | --- | --- | --- | --- |
| Pending | {{Unassigned until confirmed}} | Pending | {{Version/hash and scope}} | Pending |

> Chỉ ghi quyết định human có bằng chứng. AI PASS và template này **không phải** là approval. Q&A **chặn** RD/BD khi còn Open.