# Requirement Template — {{Title}}

| Metadata | Giá trị |
| --- | --- |
| Document ID | {{Document ID}} |
| Version | {{Version}} |
| Status | Draft |
| Related Documents | {{ID, link, version, approval evidence của nguồn}} |
| Domain / Scope | {{Domain và MVP scope}} |
| Owner / Updated | {{Người phụ trách / thời điểm + múi giờ}} |

> Template v2 — Pending Human Approval. Sao chép sang `docs/requirements/`; thay thế placeholder. N/A cần lý do. Thiếu thông tin ghi Pending/Q&A. Chỉ dùng dữ liệu tổng hợp; không bao giờ bao gồm credential hoặc dữ liệu nhân viên thật. Đánh dấu Confirmed, Proposal hoặc Needs clarification. Template này **không** phê duyệt tài liệu sinh ra.

Áp dụng [Requirement Rules](../rules/requirement-rules.md), [Documentation Rules](../rules/documentation-rules.md), [Quality Gate - Requirement](../quality-gates.md#requirement), [QA Gate](../quality-gates.md#qa), [Project Rules](../rules/global/project-rules.md §GLOBAL-PROJ-06,08,09,10), [Review Rules](../rules/phases/review-rules.md §PHASE-REVIEW-05,07,08,10), [AI Governance Rules](../rules/global/ai-governance-rules.md §GLOBAL-AI-06,07), [Requirement Review Checklist](../checklists/requirement-review-checklist.md) và [Traceability Matrix](traceability-matrix-template.md) khi phù hợp.

## 1. Business Context

### 1.1 Business Need & Outcome
{{Mô tả nhu cầu nghiệp vụ, kết quả mong đợi, pain point hiện tại. Trích dẫn charter/approved source.}}

### 1.2 Stakeholders & Actors
| Actor / Role | Trách nhiệm nghiệp vụ | Nguồn phê duyệt | Trạng thái |
| --- | --- | --- | --- |
| {{Actor}} | {{Mô tả}} | {{ID/link}} | {{Confirmed / Pending}} |

### 1.3 Constraints & Assumptions
| ID | Ràng buộc / Giả định | Nguồn | Phạm vi ảnh hưởng | Trạng thái |
| --- | --- | --- | --- | --- |
| {{ID}} | {{Không coi giả định là confirmed}} | {{RD/Q&A}} | {{IDs}} | {{Confirmed / Q&A / Pending}} |

## 2. Scope

### 2.1 In Scope (MVP)
| Feature Area | Expected Functions | Source ID / Decision | Status |
| --- | --- | --- | --- |
| {{Approved scope}} | {{Mô tả}} | {{ID/link}} | {{Confirmed / Proposal}} |

### 2.2 Out of Scope (MVP)
| Feature | Lý do | Nguồn quyết định |
| --- | --- | --- |
| {{Feature}} | {{Lý do}} | {{ID/link}} |

## 3. Functional Requirements

| Req ID | Name | Description | Actor | Priority | Acceptance Criteria IDs | Source / Status |
| --- | --- | --- | --- | --- | --- | --- |
| {{REQ-xx}} | {{Tên}} | {{Mô tả nghiệp vụ}} | {{Actor}} | {{High/Med/Low}} | {{AC IDs}} | {{Confirmed / Proposal / Q&A}} |

## 4. Non-Functional Requirements

| NFR ID | Category | Requirement | Threshold / Metric | Source / Decision | Status |
| --- | --- | --- | --- | --- | --- |
| {{NFR-xx}} | {{Performance/Security/Usability...}} | {{Yêu cầu}} | {{Ngưỡng đo lường hoặc N/A + lý do}} | {{ID/link}} | {{Confirmed / Pending}} |

## 5. Business Rules

| Rule ID | Condition | Required Outcome | Source / Approval | Status |
| --- | --- | --- | --- | --- |
| {{BR-xx}} | {{Điều kiện approved}} | {{Kết quả approved}} | {{RD/Q&A}} | {{Confirmed / Pending}} |

## 6. Data Requirements (Logical)

| Data Concept | Owner | Attributes (Logical) | Relationships | Lifecycle Rules | Source |
| --- | --- | --- | --- | --- | --- |
| {{Logical entity}} | {{Domain}} | {{Thuộc tính nghiệp vụ}} | {{Mối quan hệ approved}} | {{Quy tắc vòng đời}} | {{IDs}} |

> **Lưu ý**: Physical schema, columns, indexes, constraints được xác nhận ở DD. Ở đây chỉ mức logical.

## 7. Acceptance Criteria

| AC ID | Requirement ID | Scenario | Given / When / Then | Priority | Status |
| --- | --- | --- | --- | --- | --- |
| {{AC-xx}} | {{REQ-xx}} | {{Tên kịch bản}} | {{Gherkin hoặc mô tả rõ ràng}} | {{High/Med/Low}} | {{Confirmed / Pending}} |

## 8. Open Questions (Q&A)

| Q&A ID | Question / Decision | Affected Req/AC IDs | Answerer / Status | Evidence / Link |
| --- | --- | --- | --- | --- |
| {{ID or None}} | {{Câu hỏi; không giả định câu trả lời}} | {{IDs}} | {{Assigned / Pending / Answered}} | {{Link / Pending}} |

## 9. Traceability Summary

| Requirement ID | Q&A ID | RD / AC ID | BD ID | DD / API ID | Code | Test Case |
| --- | --- | --- | --- | --- | --- | --- |
| {{IDs and links}} | {{Reference}} | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not created |

## 10. Review & Human Approval Record

### 10.1 AI Review
| Review ID / Version | Result | Findings | Independent Reviewer / Date |
| --- | --- | --- | --- |
| {{Link / Pending}} | Pending | {{Link}} | {{Reviewer}} |

### 10.2 Human Approval
| Decision | Approver | Timestamp + Timezone | Exact Version/Scope | Evidence |
| --- | --- | --- | --- | --- |
| Pending | {{Unassigned until confirmed}} | Pending | {{Version/hash and scope}} | Pending |

> Chỉ ghi quyết định human có bằng chứng. AI PASS và template này **không phải** là approval.