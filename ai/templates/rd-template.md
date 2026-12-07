# Requirements Definition (RD) Template — {{Title}}

| Metadata | Giá trị |
| --- | --- |
| Document ID | {{Document ID}} |
| Version | {{Version}} |
| Status | Draft |
| Related Documents | {{ID, link, version, approval evidence của Requirement + Q&A đã approve}} |
| Domain / Scope | {{Domain và MVP scope}} |
| Owner / Updated | {{Người phụ trách / thời điểm + múi giờ}} |

> Template v2 — Pending Human Approval. Sao chép sang `docs/rd/`; thay thế placeholder. N/A cần lý do. Thiếu thông tin ghi Pending/Q&A. Chỉ dùng dữ liệu tổng hợp. Template này **không** phê duyệt tài liệu sinh ra.

Áp dụng [Requirement Rules](../rules/requirement-rules.md), [Documentation Rules](../rules/documentation-rules.md), [Quality Gate - RD](../quality-gates.md#rd), [Project Rules](../rules/global/project-rules.md §GLOBAL-PROJ-06,08,09,10), [Review Rules](../rules/phases/review-rules.md §PHASE-REVIEW-05,07,08,10), [AI Governance Rules](../rules/global/ai-governance-rules.md §GLOBAL-AI-06,07), [Requirement Review Checklist](../checklists/requirement-review-checklist.md) và [Traceability Matrix](traceability-matrix-template.md) khi phù hợp.

## 1. Overview & Traceability

### 1.1 Source Requirements
| Requirement ID | Version | Approval Evidence | Scope Covered |
| --- | --- | --- | --- |
| {{REQ-xx}} | {{v.x.x}} | {{Link}} | {{Feature area}} |

### 1.2 Resolved Q&A Applied
| Q&A ID | Decision | Applied To |
| --- | --- | --- |
| {{QA-xx}} | {{Confirmed value}} | {{RD sections}} |

### 1.3 Open Q&A (Blocking)
| Q&A ID | Question | Blocks RD Section |
| --- | --- | --- |
| {{QA-xx}} | {{...}} | {{Section}} |

> **Q&A Open chặn RD approval**. Không được approve RD khi còn Q&A Open ảnh hưởng scope.

## 2. Use Cases

| UC ID | Name | Actor | Trigger | Primary Outcome | Priority | Source Req/AC |
| --- | --- | --- | --- | --- | --- | --- |
| {{UC-xx}} | {{Tên use case}} | {{Actor}} | {{Sự kiện kích hoạt}} | {{Kết quả chính}} | {{High/Med/Low}} | {{REQ/AC IDs}} |

### 2.1 Use Case Details (per UC)

#### UC-xx: {{Use Case Name}}
| Field | Description |
| --- | --- |
| Actor | {{Actor chính}} |
| Preconditions | {{Trạng thái trước khi bắt đầu}} |
| Postconditions | {{Trạng thái sau khi hoàn thành thành công}} |
| Main Flow | 1. {{Step 1}}<br>2. {{Step 2}}<br>... |
| Alternative Flows | A1: {{Mô tả}} tại step {{n}}<br>A2: {{Mô tả}} tại step {{n}} |
| Exception Flows | E1: {{Mô tả}} tại step {{n}} |
| Business Rules | {{BR IDs áp dụng}} |
| Data Concepts | {{Logical entities tham chiếu}} |

## 3. Acceptance Criteria

| AC ID | UC ID | Scenario | Given / When / Then | Test Type | Priority | Source Q&A |
| --- | --- | --- | --- | --- | --- | --- |
| {{AC-xx}} | {{UC-xx}} | {{Tên kịch bản}} | {{Gherkin format}} | {{Unit/Integration/E2E}} | {{High/Med/Low}} | {{QA IDs}} |

## 4. Non-Functional Requirements

| NFR ID | Category | Requirement | Metric / Threshold | Verification Method | Source Req/Q&A | Status |
| --- | --- | --- | --- | --- | --- | --- |
| {{NFR-xx}} | {{Performance/Security/Reliability/Usability/Maintainability/Portability}} | {{Mô tả}} | {{Số liệu đo lường hoặc N/A + lý do}} | {{Test/Review/Analysis}} | {{IDs}} | {{Confirmed / Pending}} |

## 5. Data Dictionary (Logical)

| Entity / Concept | Owner | Attributes (Logical) | Relationships | Constraints / Rules | Source |
| --- | --- | --- | --- | --- | --- |
| {{Logical entity}} | {{Domain}} | {{Tên: loại nghiệp vụ, required?}} | {{FK, cardinality, cascade}} | {{Unique, check, business rule}} | {{Req/AC/QA IDs}} |

> Physical schema (columns, types, indexes, constraints) thuộc DD. Đây là mức logical cho BD reference.

## 6. API Contracts (High-Level)

| API ID | Operation | Purpose | Input Concepts | Output Concepts | Error Scenarios | AuthZ Intent | Source UC/AC |
| --- | --- | --- | --- | --- | --- | --- | --- |
| {{API-xx}} | {{POST /api/...}} | {{Mục đích nghiệp vụ}} | {{Logical input}} | {{Logical output}} | {{Mã lỗi, điều kiện}} | {{Role/Scope}} | {{IDs}} |

> Chi tiết OpenAPI spec (schema, parameters, examples) thuộc DD. RD chỉ mức concept.

## 7. Business Rules (Consolidated)

| Rule ID | Condition | Required Outcome | Source AC/QA | Status |
| --- | --- | --- | --- | --- |
| {{BR-xx}} | {{Điều kiện}} | {{Kết quả bắt buộc}} | {{IDs}} | {{Confirmed / Pending}} |

## 8. Constraints & Assumptions

| ID | Statement | Type | Source | Affected Scope | Status |
| --- | --- | --- | --- | --- | --- |
| {{ID}} | {{Mô tả}} | {{Constraint / Assumption}} | {{Req/QA}} | {{UC/AC/NFR IDs}} | {{Confirmed / Q&A / Pending}} |

## 9. Dependencies

| Dependency ID | External System / Domain | Interface / Contract | Impact if Unavailable | Mitigation | Source |
| --- | --- | --- | --- | --- | --- |
| {{DEP-xx}} | {{Tên}} | {{API/Event/Data}} | {{Mô tả}} | {{Fallback/Queue/Defer}} | {{IDs}} |

## 10. Traceability Matrix

| Requirement / Q&A / AC ID | UC ID | NFR ID | Data Concept | API ID | BR ID | BD ID | DD ID | Code | Test Case |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| {{IDs and links}} | {{Reference}} | {{Reference}} | {{Reference}} | {{Reference}} | {{Reference}} | Pending / Not created | Pending / Not created | Pending / Not created | Pending / Not created |

## 11. Review & Human Approval Record

### 11.1 AI Review
| Review ID / Version | Result | Findings | Independent Reviewer / Date |
| --- | --- | --- | --- |
| {{Link / Pending}} | Pending | {{Link}} | {{Reviewer}} |

### 11.2 Human Approval
| Decision | Approver | Timestamp + Timezone | Exact Version/Scope | Evidence |
| --- | --- | --- | --- | --- |
| Pending | {{Unassigned until confirmed}} | Pending | {{Version/hash and scope}} | Pending |

> Chỉ ghi quyết định human có bằng chứng. AI PASS và template này **không phải** là approval. RD phải có **tất cả Q&A resolved** trong scope trước khi Human Approve.