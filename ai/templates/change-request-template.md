# Change Request (CR) Template — {{Title}}

| Metadata | Giá trị |
| --- | --- |
| Document ID | {{Document ID}} |
| Version | {{Version}} |
| Status | Draft |
| Related Documents | {{ID, link, version và approval evidence của nguồn}} |
| Domain / Scope | {{Phạm vi}} |
| Owner / Updated | {{Người phụ trách / thời điểm + múi giờ}} |

> Template v2 — Pending Human Approval. Sao chép sang `docs/cr/`; thay metadata/placeholder; không ghi đè template. ID là placeholder, không áp chuẩn ID toàn dự án. N/A cần lý do; thiếu thông tin ghi Pending/Q&A. Không dữ liệu thật hoặc secret. Template này **không** phê duyệt tài liệu sinh ra.

Áp dụng [Quality Gates](../quality-gates.md), [Project Rules](../rules/global/project-rules.md §GLOBAL-PROJ-06,08,09,10), [Review Rules](../rules/phases/review-rules.md §PHASE-REVIEW-05,07,08,10), [AI Governance Rules](../rules/global/ai-governance-rules.md §GLOBAL-AI-06,07), [Change Management Rules](../rules/global/change-management-rules.md §GLOBAL-CM-10), [Analyze Change Request Skill](../skills/analyze-change-request/SKILL.md), [Impact Analysis Template](impact-analysis-template.md) và [Traceability Matrix](traceability-matrix-template.md).

## 1. Nguồn & Mục tiêu

{{Người yêu cầu, thời điểm/múi giờ, evidence, lý do và kết quả mong muốn. Có thể lập CR draft khi chưa phân tích đủ.}}

| Trường | Giá trị |
| --- | --- |
| Requestor | {{Tên / Role}} |
| Timestamp | {{YYYY-MM-DD HH:mm TZ}} |
| Evidence Link | {{Ticket / Email / Meeting note / Issue link}} |
| Business Reason | {{Tại sao cần thay đổi: defect, enhancement, regulation, tech debt}} |
| Desired Outcome | {{Kết quả mong đợi sau change}} |
| Urgency | {{Low / Medium / High / Critical}} |

## 2. Hiện trạng & Đề xuất

| Affected ID / Baseline Version | Hiện trạng | Thay đổi đề xuất | Trong/Ngoài Phạm vi | Acceptance Criteria cho Change |
| --- | --- | --- | --- | --- |
| {{ID/link}} | {{Mô tả hiện tại}} | {{Mô tả thay đổi}} | {{In Scope / Out of Scope}} | {{Đã xác nhận hoặc Q&A}} |

## 3. Phương án & Impact Analysis

{{Link [Impact Analysis](impact-analysis-template.md); giữ nguyên/thay đổi, dependency, rủi ro và đề xuất lựa chọn. Không quyết định thay user.}}

| Option | Mô tả | Ưu điểm | Nhược điểm | Effort Estimate | Risk | Recommendation |
| --- | --- | --- | --- | --- | --- | --- |
| {{Option A}} | {{Chi tiết}} | {{Pros}} | {{Cons}} | {{Story points / Days}} | {{Risk}} | {{Yes/No}} |
| {{Option B}} | {{Chi tiết}} | {{Pros}} | {{Cons}} | {{Story points / Days}} | {{Risk}} | {{Yes/No}} |

> Impact Analysis chi tiết trong tài liệu riêng. CR chỉ tóm tắt kết luận.

## 4. Cập nhật & Duyệt lại (Re-approval Gates)

| Artifact / ID | Baseline Revision | Thay đổi / Dependency | Review / Approval Cần Trước Khi Áp Dụng |
| --- | --- | --- | --- |
| {{Reference}} | {{Version}} | {{Hành động: Create/Update/Delete/Deprecate}} | {{Gate/Approver cần chỉ định: Requirement/QA/RD/BD/DD/Code/Test/Deployment}} |

> **Quan trọng**: CR chưa approve **không cấp quyền** sửa baseline đã approve. Mọi artifact bị ảnh hưởng phải qua lại gate tương ứng.

## 5. Câu hỏi & Quyết định

{{Q&A; link AI Review/Human Approval đúng phạm vi.}}

| Q&A ID | Câu hỏi | Quyết định / Trạng thái | Affected Artifacts | Evidence |
| --- | --- | --- | --- | --- |
| {{ID}} | {{Câu hỏi}} | {{Resolved / Pending / Deferred}} | {{IDs}} | {{Link}} |

## 6. Migration & Rollback Plan (nếu áp dụng)

| Step | Action | Verification | Rollback Action | Owner |
| --- | --- | --- | --- | --- |
| {{1}} | {{Deploy migration / Config change / Code deploy}} | {{Smoke test / Health check}} | {{Rollback migration / Revert config / Rollback deploy}} | {{Team/Person}} |

## 7. Review & Human Approval Record

### 7.1 AI Review
| Review ID / Version | Result | Findings | Independent Reviewer / Date |
| --- | --- | --- | --- |
| {{Link / Pending}} | Pending | {{Link}} | {{Reviewer}} |

### 7.2 Human Approval
| Decision | Approver | Thời điểm + Múi giờ | Exact Version/Scope | Evidence |
| --- | --- | --- | --- | --- |
| Pending | {{Cần chỉ định}} | Pending | {{Version/hash and scope}} | Pending |

> Chỉ ghi Approve / Request changes / Reject khi có quyết định thực tế đúng phiên bản. Template hoặc AI Review PASS **không** phê duyệt tài liệu sinh ra. CR approval ≠ quyền sửa baseline; từng artifact phải qua gate của nó.