# Basic Design (BD) Template — {{Title}}

| Metadata | Giá trị |
| --- | --- |
| Document ID | {{Document ID}} |
| Version | {{Version}} |
| Status | Draft |
| Related Documents | {{ID, link, version, approval evidence của RD đã approve}} |
| Domain / Scope | {{Domain và MVP scope}} |
| Owner / Updated | {{Người phụ trách / thời điểm + múi giờ}} |

> Template v2 — Pending Human Approval. Sao chép sang `docs/bd/`; thay thế placeholder. N/A cần lý do. Thiếu thông tin ghi Pending/Q&A. Chỉ dùng dữ liệu tổng hợp; không bao gồm credential hoặc dữ liệu nhân viên thật. Đánh dấu Confirmed, Proposal hoặc Needs clarification. Template này **không** phê duyệt tài liệu sinh ra.

Áp dụng [Design Principles](../context/design-principles.md), [Basic Design Rules](../rules/basic-design-rules.md), [Quality Gate - BD](../quality-gates.md#bd), [BD Review Checklist](../checklists/bd-review-checklist.md), [Project Rules](../rules/global/project-rules.md §GLOBAL-PROJ-06,08,09,10), [Review Rules](../rules/phases/review-rules.md §PHASE-REVIEW-05,07,08,10), [AI Governance Rules](../rules/global/ai-governance-rules.md §GLOBAL-AI-06,07), [Traceability Matrix](traceability-matrix-template.md) và [Impact Analysis](impact-analysis-template.md) khi phù hợp.

## 1. Business Overview & Scope

### 1.1 Purpose & Outcome
{{Nhu cầu/kết quả nghiệp vụ; trích dẫn Requirement/RD IDs đã approve.}}

### 1.2 MVP Scope
| In Scope | Out of Scope / Deferred | Source ID / Decision | Status |
| --- | --- | --- | --- |
| {{Approved scope}} | {{Chỉ nếu established upstream}} | {{ID/link}} | {{Confirmed / Proposal}} |

### 1.3 Constraints & Open Questions
| ID | Statement / Question | Source | Affected Scope | Status / Owner |
| --- | --- | --- | --- | --- |
| {{ID}} | {{Không coi giả định là confirmed}} | {{RD/Q&A}} | {{IDs}} | {{Confirmed / Q&A / Pending}} |

## 2. Actors & Roles
| Actor / Role | Approved Responsibility | Allowed Outcome / Data Scope | Source ID | Status |
| --- | --- | --- | --- | --- |
| {{Actor; không suy đoán từ tên role}} | {{Mô tả}} | {{Approved policy hoặc Q&A}} | {{ID}} | {{Confirmed / Pending}} |

## 3. Function List
| Function ID | Name | User Goal / Outcome | Actor | Screen/API | RD / AC IDs | MVP Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| {{BD-FN-xx}} | {{Tên}} | {{Kết quả}} | {{Actor}} | {{Reference hoặc N/A + lý do}} | {{IDs}} | {{In/Out/Proposal}} |

## 4. Overall Business Flow
{{Giải thích trigger, participants, outcomes theo ngôn ngữ nghiệp vụ.}}

```mermaid
flowchart LR
  A["{{Actor / trigger}}"] --> B["{{Business function}}"] --> C["{{Business outcome}}"]
```

| Flow ID | Step | Actor / Responsibility | What Happens / Decision | Next Outcome | Source / Function ID |
| --- | --- | --- | --- | --- | --- | --- |
| {{BD-FLOW-xx}} | {{1}} | {{Actor}} | {{Business-readable step}} | {{Outcome}} | {{IDs}} |

## 5. Screen List & Navigation
| Screen ID | Name / Purpose | Actor | Entry / Exit | Function IDs | Status |
| --- | --- | --- | --- | --- | --- | --- |
| {{BD-SCR-xx}} | {{Mục đích}} | {{Actor}} | {{Entry/exit}} | {{IDs}} | {{Confirmed / N/A + lý do}} |

```mermaid
flowchart LR
  A["{{Screen A}}"] -->|"{{Approved event}}"| B["{{Screen B}}"]
```

N/A rationale: {{Với scope API-only/background, giải thích tại sao không có screen/navigation.}}

## 6. Function Business Design

> Lặp cho từng Function ID. Tách function khi actor, outcome, rules hoặc exceptions khác biệt vật chất.

### 6.x {{Function ID}} — {{Function Name}}

| Field | Description |
| --- | --- |
| Requirement / RD / AC | {{IDs, links và approved versions}} |
| Purpose / User Outcome | {{Tại sao actor thực hiện và kết quả dự định}} |
| Actor | {{Approved actor(s)}} |
| Preconditions / Trigger | {{Trạng thái bắt đầu approved và event}} |
| Postconditions | {{Kết quả quan sát được và business state kết quả; source}} |
| Screen / Wireframe | {{Screen ID/sketch dưới hoặc N/A + lý do}} |
| Input / Output | {{Thông tin cấp business entered/received và shown/returned; IDs}} |
| Authorization Intent | {{Approved actor/action/resource scope hoặc Q&A}} |

#### Wireframe (khi applicable)
```text
+------------------------------------------------+
| {{Screen title}}                               |
| {{Label}} [ {{Field / displayed value}}       ]|
| [ {{Primary action}} ]   [ {{Secondary action}} ]|
| {{Validation / result message area}}            |
+------------------------------------------------+
```
N/A rationale: {{Tại sao không áp dụng screen; chỉ dùng ví dụ tổng hợp.}}

#### Screen Items
| Item ID | Label / Purpose | Type / Display Intent | Required / Editable | Validation & Source ID |
| --- | --- | --- | --- | --- |
| {{BD-ITEM-xx}} | {{Business meaning}} | {{Human-readable type}} | {{As approved}} | {{ID hoặc Pending}} |

#### Screen Events
| Event ID | Trigger | Preconditions | Business Response / Visible Result | Function / Rule ID |
| --- | --- | --- | --- | --- |
| {{BD-EVT-xx}} | {{Event}} | {{Condition}} | {{Outcome}} | {{IDs}} |
N/A rationale: {{Tại sao không có screen events.}}

#### Processing Flow
```mermaid
flowchart TD
  A["{{Trigger}}"] --> B["{{Business action}}"] --> C{"{{Approved decision}}"}
  C -->|"{{Condition}}"| D["{{Outcome}}"]
  C -->|"{{Alternative}}"| E["{{Exception / alternate outcome}}"]
```
| Step | Actor / Responsibility | Processing & Decision in Business Terms | Source ID |
| --- | --- | --- | --- |
| {{1}} | {{Who/what}} | {{Action, condition và outcome}} | {{RD/AC/Q&A}} |

#### Business Rules
| Rule ID | Condition | Required Outcome | Source / Approval | Status |
| --- | --- | --- | --- | --- | --- |
| {{BD-RULE-xx}} | {{Approved condition}} | {{Approved result}} | {{RD/Q&A}} | {{Confirmed / Pending}} |

#### Exception Flow
| Exception ID | Condition | User/System Outcome | Recovery / Next State | Source ID / Q&A |
| --- | --- | --- | --- | --- | --- |
| {{BD-EX-xx}} | {{Known condition}} | {{Approved behavior}} | {{Approved recovery hoặc N/A + lý do}} | {{IDs}} |

#### Data Processing
| Data Concept | Owner | Read / Create / Change / Retire Intent | Source / Lifecycle Rule | Downstream Use |
| --- | --- | --- | --- | --- | --- |
| {{Logical entity}} | {{Domain}} | {{Business-level operation}} | {{RD/Q&A}} | {{Function/domain hoặc N/A + lý do}} |

> Giữ logical concepts/ownership ở đây; physical tables và columns thuộc DD.

#### Function Traceability
| BD Function/Rule/Screen/Data ID | Requirement / Q&A / RD / AC | DD / API | Test Case |
| --- | --- | --- | --- | --- |
| {{BD ID}} | {{Reference}} | Pending / Not created | Pending / Not created |

## 7. Database Design & ERD (Logical)
| Entity ID / Name | Business Meaning | Owning Domain | Relationships / Lifecycle | Source IDs |
| --- | --- | --- | --- | --- | --- |
| {{BD-DATA-xx}} | {{Logical concept; không physical columns}} | {{Domain}} | {{Approved relationship hoặc Q&A}} | {{IDs}} |

```mermaid
erDiagram
  {{ENTITY_A}} ||--o{ {{ENTITY_B}} : "{{approved business relationship}}"
```
N/A rationale: {{Tại sao persistent/shared data design không áp dụng.}}

## 8. Authorization Design
| Authorization ID | Actor | Action | Business Resource / Scope | Expected Allow/Deny Outcome | Source / Q&A |
| --- | --- | --- | --- | --- | --- | --- |
| {{BD-AUTH-xx}} | {{Approved actor}} | {{Action}} | {{Resource/scope}} | {{Approved policy}} | {{RD/Q&A}} |

> Không suy đoán permission từ tên role. Unresolved policy phải là Q&A và chặn dependent design.

## 9. API Design & System Architecture

### 9.1 System Context & Responsibilities
```mermaid
flowchart LR
  U["{{Actor}}"] --> UI["{{Frontend responsibility}}"] --> API["REST API boundary"] --> MOD["{{Domain responsibility}}"] --> DB[("PostgreSQL")]
```
| Component / Interface | Responsibility | Dependency | Function IDs | Status / Decision |
| --- | --- | --- | --- | --- | --- |
| {{Logical component/API responsibility}} | {{Business/system responsibility, không class/method}} | {{Approved dependency}} | {{IDs}} | {{Confirmed / Proposal / Q&A}} |

### 9.2 API Interaction Summary
| Interaction ID | Initiator | Business Purpose | Information Exchanged at Concept Level | Authorization Intent | DD / OpenAPI |
| --- | --- | --- | --- | --- | --- | --- |
| {{BD-API-xx}} | {{Actor/component}} | {{Mục đích}} | {{Concepts, không full schema}} | {{ID}} | Pending / Not created |
N/A rationale: {{Tại sao không có API/integration.}}

## 10. Non-Functional Requirements
| NFR ID | Approved Quality / Constraint | BD-Level Response | Source / Decision / Q&A | Status |
| --- | --- | --- | --- | --- | --- |
| {{RD-NFR-ID}} | {{Yêu cầu}} | {{High-level response}} | {{RD/Q&A/ADR}} | {{Confirmed / Pending}} |

> Không tự tạo threshold; giải thích N/A dựa trên reviewed upstream.

## 11. Dependencies & Impact Analysis
| Dependency / Affected Artifact | Direction / Owner | Effect on Function/Data/API | Risk / Mitigation | Source / Status |
| --- | --- | --- | --- | --- | --- |
| {{ID}} | {{Domain/component}} | {{Effect}} | {{Mitigation hoặc Q&A}} | {{Reference}} |

Impact Analysis: {{Link record hiện tại hoặc N/A + lý do cho BD mới không có baseline change.}}

## 12. Traceability, Q&A, Review & Human Approval

### 12.1 Traceability Summary
| Requirement / Q&A / RD / AC ID | BD Function / Rule / Screen / Data / API ID | DD / API | Code | Test Case / Result |
| --- | --- | --- | --- | --- | --- |
| {{IDs and links}} | {{BD IDs}} | Pending / Not created | Pending / Not created | Pending / Not created |

### 12.2 Open Q&A
| Q&A ID | Question / Decision | Affected IDs / Blocked Scope | Answerer / Status | Evidence |
| --- | --- | --- | --- | --- | --- |
| {{ID or None}} | {{Câu hỏi; không assumed answer}} | {{IDs}} | {{Assigned / Pending / Answered}} | {{Link / Pending}} |

### 12.3 AI Review
| Review ID / Version | Result | Findings | Independent Reviewer / Date |
| --- | --- | --- | --- |
| {{Link / Pending}} | Pending | {{Link}} | {{Reviewer}} |

### 12.4 Human Approval
| Decision | Approver | Timestamp + Timezone | Exact Version/Scope | Evidence |
| --- | --- | --- | --- | --- | --- |
| Pending | {{Unassigned until confirmed}} | Pending | {{Version/hash and scope}} | Pending |

> Chỉ ghi quyết định human có bằng chứng. AI PASS và template này **không phải** là approval.