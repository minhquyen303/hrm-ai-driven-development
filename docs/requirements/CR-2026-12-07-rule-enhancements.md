# Change Request: Rule Enhancements from Remediation Plan

| Metadata | Giá trị |
|---|---|
| Document ID | CR-2026-12-07-001 |
| Version | v0.2 |
| Status | **Human Accepted — Pending AI Review** |
| Related Documents | `ai/rules/phases/review-rules.md`, `ai/rules/global/ai-governance-rules.md`, `ai/templates/impact-analysis-template.md` |
| Domain / Scope | Global Rules / All Domains |
| Owner / Updated | AI Reviewer / 2026-12-07 UTC+7 |

> Template v2 — Pending Human Approval. Sao chép sang `docs/requirements/`; thay thế placeholder. N/A cần lý do. Thiếu thông tin ghi Pending/Q&A. Chỉ dùng dữ liệu tổng hợp; không bao giờ bao gồm credential hoặc dữ liệu nhân viên thật. Đánh dấu Confirmed, Proposal hoặc Needs clarification. Template này **không** phê duyệt tài liệu sinh ra.

## 1. Business Context

### 1.1 Business Need & Outcome
Cần bổ sung các rule mới vào `review-rules.md` và `ai-governance-rules.md` theo Remediation Plan đã được Human Approve (APPROVE RULE REMEDIATION PLAN — WITH CONDITIONS) để:
- Đảm bảo traceability matrix version sync giữa các artifact (PHASE-REVIEW-13)
- Mở rộng AI Governance rules bao phủ các scenario thực tế (GLOBAL-AI-16 đến GLOBAL-AI-25)

### 1.2 Stakeholders & Actors
| Actor / Role | Trách nhiệm nghiệp vụ | Nguồn phê duyệt | Trạng thái |
|---|---|---|---|
| Project Owner | Phê duyệt thay đổi rule baseline | AGENTS.md | Confirmed |
| AI Reviewer | Tạo CR, Impact Analysis, áp dụng fix | AGENTS.md | Confirmed |

### 1.3 Constraints & Assumptions
| ID | Ràng buộc / Giả định | Nguồn | Phạm vi ảnh hưởng | Trạng thái |
|---|---|---|---|---|
| CON-001 | Rule mới phải tuân thủ template rule table format | documentation-rules.md GLOBAL-DOC-01 | review-rules.md, ai-governance-rules.md | Confirmed |
| CON-002 | Version chỉ tăng khi Human Approve (GLOBAL-CM-10) | change-management-rules.md | Version bump từ v1.1 → v1.2 | Confirmed |

## 2. Scope

### 2.1 In Scope (MVP)
| Feature Area | Expected Functions | Source ID / Decision | Status |
|---|---|---|---|
| review-rules.md | Thêm PHASE-REVIEW-13: Traceability Matrix Version Sync | Remediation Plan FIND-RULES-014 resolution | **Applied v1.2** |
| review-rules.md | Thêm PHASE-REVIEW-14: Scenario Validation | Human Decision on FIND-RULES-v2-004 | **Applied v1.3** |
| ai-governance-rules.md | Thêm GLOBAL-AI-16 đến GLOBAL-AI-25 (10 rules mới) | Remediation Plan FIND-RULES-007/008 resolution | **Applied v1.2** |
| AGENTS.md | Thêm Execution Control reference (GLOBAL-AI-16..25 summary) | Human Decision on FIND-RULES-v2-006 | **Applied** |

### 2.2 Out of Scope (MVP)
| Feature | Lý do | Nguồn quyết định |
|---|---|---|
| Sửa các rule hiện có khác | Chỉ thêm rule mới theo remediation plan | Remediation Plan |

## 3. Functional Requirements

| Req ID | Name | Description | Actor | Priority | Acceptance Criteria IDs | Source / Status |
|---|---|---|---|---|---|---|
| CR-REQ-001 | PHASE-REVIEW-13 | Traceability Matrix Version Sync rule | AI Reviewer | High | CR-AC-001, CR-AC-002 | **Applied v1.2** |
| CR-REQ-002 | PHASE-REVIEW-14 | Scenario Validation rule | AI Reviewer | High | CR-AC-013, CR-AC-014 | **Applied v1.3** |
| CR-REQ-003 | GLOBAL-AI-16 | No auto PASS with missing approval/Critical finding | AI Reviewer | High | CR-AC-003 | **Applied v1.2** |
| CR-REQ-004 | GLOBAL-AI-17 | No auto status change to Approved | AI Reviewer | High | CR-AC-004 | **Applied v1.2** |
| CR-REQ-005 | GLOBAL-AI-18 | Placeholder must have reason/Q&A link | AI Reviewer | Medium | CR-AC-005 | **Applied v1.2** |
| CR-REQ-006 | GLOBAL-AI-19 | ID generation must check registry | AI Reviewer | Medium | CR-AC-006 | **Applied v1.2** |
| CR-REQ-007 | GLOBAL-AI-20 | Must read exact approved version | AI Reviewer | High | CR-AC-007 | **Applied v1.2** |
| CR-REQ-008 | GLOBAL-AI-21 | Verify Human Approval before phase transition | AI Reviewer | High | CR-AC-008 | **Applied v1.2** |
| CR-REQ-009 | GLOBAL-AI-22 | Secret detection → immediate report | AI Reviewer | Critical | CR-AC-009 | **Applied v1.2** |
| CR-REQ-010 | GLOBAL-AI-23 | Test expected result from AC/REQ, not code | AI Reviewer | High | CR-AC-010 | **Applied v1.2** |
| CR-REQ-011 | GLOBAL-AI-24 | Test execution must report all cases | AI Reviewer | High | CR-AC-011 | **Applied v1.2** |
| CR-REQ-012 | GLOBAL-AI-25 | Handoff must include version/approval/Q&A | AI Reviewer | Medium | CR-AC-012 | **Applied v1.2** |
| CR-REQ-013 | AGENTS.md Execution Control Ref | Brief reference to GLOBAL-AI-16..25 in AGENTS.md | AI Reviewer | Medium | CR-AC-015 | **Applied** |

## 4. Non-Functional Requirements

| NFR ID | Category | Requirement | Threshold / Metric | Source / Decision | Status |
|---|---|---|---|---|---|
| CR-NFR-001 | Consistency | Rule format tuân thủ template | 100% rule table columns populated | documentation-rules.md GLOBAL-DOC-01 | Confirmed |
| CR-NFR-002 | Traceability | Mọi rule mới có traceability | Rule ID, source, verification method | documentation-rules.md GLOBAL-DOC-06 | Confirmed |

## 5. Business Rules

| Rule ID | Condition | Required Outcome | Source / Approval | Status |
|---|---|---|---|---|
| CR-BR-001 | Thêm rule mới vào baseline đã approve | Phải qua CR + Impact Analysis + Human Approve | change-management-rules.md GLOBAL-CM-01 | Confirmed |
| CR-BR-002 | Version bump | Chỉ tăng khi Human Approve (GLOBAL-CM-10) | change-management-rules.md GLOBAL-CM-10 | Confirmed |

## 6. Data Requirements (Logical)

| Data Concept | Owner | Attributes (Logical) | Relationships | Lifecycle Rules | Source |
|---|---|---|---|---|---|
| Rule Artifact | Global | Document ID, Version, Status, Rules[] | Referenced by all phases | Versioned per GLOBAL-CM-10 | project-rules.md |

> **Lưu ý**: Physical schema, columns, indexes, constraints được xác nhận ở DD. Ở đây chỉ mức logical.

## 7. Acceptance Criteria

| AC ID | Requirement ID | Scenario | Given / When / Then | Priority | Status |
|---|---|---|---|---|---|
| CR-AC-001 | CR-REQ-001 | PHASE-REVIEW-13 added | Given review-rules.md v1.1 When add PHASE-REVIEW-13 Then rule table has 13 rules with correct format | High | Proposed |
| CR-AC-002 | CR-REQ-001 | Matrix Version check | Given artifact with Matrix Version When upstream Matrix Version changes Then review finding NEED_HUMAN or FAIL | High | Proposed |
| CR-AC-003 | CR-REQ-002 | GLOBAL-AI-16 | Given review with Critical finding When AI outputs PASS Then finding reports FAIL/NEED_HUMAN | High | Proposed |
| CR-AC-004 | CR-REQ-003 | GLOBAL-AI-17 | Given artifact Proposed When AI tries to change Status to Approved Then blocked | High | Proposed |
| CR-AC-005 | CR-REQ-004 | GLOBAL-AI-18 | Given artifact with TBD When no reason/Q&A link Then finding Minor | Medium | Proposed |
| CR-AC-006 | CR-REQ-005 | GLOBAL-AI-19 | Given new ID needed When registry check not done Then finding Major | Medium | Proposed |
| CR-AC-007 | CR-REQ-006 | GLOBAL-AI-20 | Given upstream v1.0 approved When AI reads v0.2 draft Then finding Major | High | Proposed |
| CR-AC-008 | CR-REQ-007 | GLOBAL-AI-21 | Given phase transition When no Human Approval record Then blocked | High | Proposed |
| CR-AC-009 | CR-REQ-008 | GLOBAL-AI-22 | Given secret in artifact When detected Then immediate report, mask value | Critical | Proposed |
| CR-AC-010 | CR-REQ-009 | GLOBAL-AI-23 | Given test case When expected result from code Then finding Major | High | Proposed |
| CR-AC-011 | CR-REQ-010 | GLOBAL-AI-24 | Given test run When Critical case skipped Then finding Critical | High | Proposed |
| CR-AC-012 | CR-REQ-012 | GLOBAL-AI-25 | Given handoff When missing version/approval/Q&A Then finding Major | Medium | Proposed |
| CR-AC-013 | CR-REQ-002 | PHASE-REVIEW-14 added | Given review-rules.md v1.2 When add PHASE-REVIEW-14 Then rule table has 14 rules with correct format (6-field scenario validation) | High | **Verified** |
| CR-AC-014 | CR-REQ-002 | Scenario Validation check | Given scenario with missing Evidence When AI outputs PASS Then finding reports FAIL; UNVERIFIED/BLOCKED status for untested | High | **Verified** |
| CR-AC-015 | CR-REQ-013 | AGENTS.md Execution Control Ref | Given AGENTS.md When Execution Control section present Then references GLOBAL-AI-16..25 with 6 key controls listed | Medium | **Verified** |

## 8. Open Questions (Q&A)

| Q&A ID | Question / Decision | Affected Req/AC IDs | Answerer / Status | Evidence / Link |
|---|---|---|---|---|
| CR-QA-001 | Có cần thêm rule PHASE-REVIEW-14 về re-review automation không? | CR-REQ-001 | Tech Lead / Pending | Pending |
| CR-QA-002 | GLOBAL-AI-22: "mask evidence" cụ thể thế nào trong review report? | CR-REQ-008 | Security Lead / Pending | Pending |

## 9. Traceability Summary

| Requirement ID | Q&A ID | RD / AC ID | BD ID | DD / API ID | Code | Test Case |
|---|---|---|---|---|---|---|
| CR-REQ-001..013 | CR-QA-001..002 | Pending | Pending | Pending | Pending | Pending |

## 10. Review & Human Approval Record

### 10.1 AI Review
| Review ID / Version | Result | Findings | Independent Reviewer / Date |
|---|---|---|---|
| Pending | Pending | Pending | Pending |

### 10.2 Human Approval
| Decision | Approver | Timestamp + Timezone | Exact Version/Scope | Evidence |
|---|---|---|---|---|
| **ACCEPT CHANGES** (Conditional) | minhquyen3031994 | 2026-12-07 UTC+7 | CR-2026-12-07-001 v0.2 / Full scope + Scenario Validation (PHASE-REVIEW-14) + AGENTS.md Execution Control ref | Verification Report + Human Decision paste (id: 65d6) |

> **Note**: Human accepted remediation plan with conditions — changes already applied per plan. This CR formalizes the acceptance. CR Acceptance ≠ Rules Baseline Approval. Rules v1.2/v1.3 still require separate Human Approval after AI Review.

> Chỉ ghi quyết định human có bằng chứng. AI PASS và template này **không phải** là approval.