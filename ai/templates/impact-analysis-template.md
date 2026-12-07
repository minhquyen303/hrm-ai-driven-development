# Impact Analysis Template — {{Title}}

| Metadata | Giá trị |
| --- | --- |
| Document ID | {{Document ID}} |
| Version | {{Version}} |
| Status | Draft |
| Related Documents | {{ID, link, version và approval evidence của nguồn CR/Task}} |
| Domain / Scope | {{Phạm vi}} |
| Owner / Updated | {{Người phụ trách / thời điểm + múi giờ}} |

> Template v2 — Pending Human Approval. Sao chép sang `docs/impact/`; thay metadata/placeholder; không ghi đè template. ID là placeholder, không áp chuẩn ID toàn dự án. N/A cần lý do; thiếu thông tin ghi Pending/Q&A. Không dữ liệu thật hoặc secret. Template này **không** phê duyệt tài liệu sinh ra.

Áp dụng [Quality Gates](../quality-gates.md), [Project Rules](../rules/global/project-rules.md §GLOBAL-PROJ-06,08,09,10), [Review Rules](../rules/phases/review-rules.md §PHASE-REVIEW-05,07,08,10), [AI Governance Rules](../rules/global/ai-governance-rules.md §GLOBAL-AI-06,07), [Change Management Rules](../rules/global/change-management-rules.md §GLOBAL-CM-10), [Analyze Change Request Skill](../skills/analyze-change-request/SKILL.md), [Change Request Template](change-request-template.md) và [Traceability Matrix](traceability-matrix-template.md).

## 1. Nguồn Thay Đổi & Baseline

{{CR/task evidence, lý do, phạm vi được phép, baseline version và approval evidence.}}

| Trường | Giá trị |
| --- | --- |
| Trigger | {{CR ID / Task / Defect / Enhancement / Regulation}} |
| CR / Task Link | {{Link}} |
| Baseline Artifacts | {{Danh sách artifact + version hiện tại đã approve}} |
| Approval Evidence | {{Link approval record cho baseline}} |
| Allowed Scope | {{Phạm vi được phép thay đổi per CR approval}} |

## 2. Affected-ID Matrix (6 Dimensions)

| Khía cạnh | Artifact / ID / Version | Tác động / Evidence | Dependency / Rủi ro | Hành động / Review lại |
| --- | --- | --- | --- | --- |
| **Business / Domain** | {{Requirement / BD / Rule IDs}} | {{Ảnh hưởng hoặc N/A + lý do}} | {{Dependency}} | {{Hành động: Update Q&A / Re-review RD / Re-approve BD...}} |
| **API / Code** | {{DD / OpenAPI / Code file/symbol}} | {{Ảnh hưởng hoặc N/A + lý do}} | {{Dependency}} | {{Hành động: Update DD / Re-review Code / Contract test...}} |
| **Data / Flyway** | {{Table / Column / Migration / Seed}} | {{Ảnh hưởng hoặc N/A + lý do}} | {{Dependency}} | {{Hành động: New migration / Data migration / Rollback plan...}} |
| **Security / Privacy** | {{AuthZ rule / Audit / PII / Secret / Crypto}} | {{Ảnh hưởng hoặc N/A + lý do}} | {{Dependency}} | {{Hành động: Threat model update / Pen test / Config review...}} |
| **Test / Traceability** | {{Test Case / Test Plan / Coverage / Matrix}} | {{Ảnh hưởng hoặc N/A + lý do}} | {{Dependency}} | {{Hành động: Add/Update test case / Re-run suite / Update matrix...}} |
| **Infra / Deployment / Docs** | {{Deployment Design / CI/CD / Runbook / README / ADR}} | {{Ảnh hưởng hoặc N/A + lý do}} | {{Dependency}} | {{Hành động: Update design / Pipeline / Runbook / Doc...}} |

> Mỗi hàng: N/A phải có lý do. Unknown tạo Q&A, **không tự ghi** "không ảnh hưởng".

## 3. Phương án, Compatibility & Phục hồi

{{So sánh phương án, migration/lock nếu có, tương thích và giới hạn phục hồi.}}

### 3.1 Option Comparison
| Option | Description | Business Impact | Technical Impact | Effort | Risk | Compatibility | Rollback Feasibility |
| --- | --- | --- | --- | --- | --- | --- | --- |
| {{Option A}} | {{Chi tiết}} | {{Impact}} | {{Impact}} | {{Estimate}} | {{Risk}} | {{Backward/Forward/Both/None}} | {{Full/Partial/None + lý do}} |
| {{Option B}} | {{Chi tiết}} | {{Impact}} | {{Impact}} | {{Estimate}} | {{Risk}} | {{Backward/Forward/Both/None}} | {{Full/Partial/None + lý do}} |

### 3.2 Migration Strategy (nếu có schema/data change)
| Phase | Action | Lock Required | Downtime Estimate | Verification | Rollback Trigger |
| --- | --- | --- | --- | --- | --- |
| {{1}} | {{Pre-deploy: backfill, shadow table, dual-write}} | {{Y/N}} | {{Minutes/Hours}} | {{Query/Check}} | {{Condition}} |
| {{2}} | {{Cutover: switch read/write, rename}} | {{Y/N}} | {{Minutes}} | {{Smoke test}} | {{Condition}} |
| {{3}} | {{Post-deploy: cleanup, monitor}} | {{N}} | {{N/A}} | {{Metrics}} | {{N/A}} |

### 3.3 Compatibility Matrix
| Artifact | Current Version | Target Version | Backward Compatible | Forward Compatible | Breaking Changes |
| --- | --- | --- | --- | --- | --- |
| {{API / Schema / Config}} | {{v.x.x}} | {{v.y.y}} | {{Y/N + detail}} | {{Y/N + detail}} | {{List}} |

## 4. Kiểm chứng & Re-approval

| Thứ tự | Artifact / Affected ID | Kiểm tra / Hồi quy | Gate / Evidence Cần |
| --- | --- | --- | --- |
| {{1}} | {{Requirement / Q&A}} | {{Review Q&A, update Requirement}} | {{QA Gate / Human Approval}} |
| {{2}} | {{RD}} | {{Verify AC still valid, update RD}} | {{RD Gate / Human Approval}} |
| {{3}} | {{BD}} | {{Verify function/rule/screen still valid}} | {{BD Gate / Human Approval}} |
| {{4}} | {{DD / OpenAPI}} | {{Verify contract, schema, migration}} | {{DD Gate / Human Approval}} |
| {{5}} | {{Code}} | {{Unit test, Integration test, Code review}} | {{Code Review Gate}} |
| {{6}} | {{Test Case}} | {{Update test cases, re-run suite}} | {{Test Gate / Human Approval}} |
| {{7}} | {{Deployment}} | {{Verify infra config, runbook, migration}} | {{Deployment Design Gate}} |
| {{8}} | {{Docs / ADR}} | {{Update affected docs}} | {{Doc Review}} |

## 5. Kết luận Đề xuất

{{Phần có thể làm, phần chặn, Q&A và quyết định cần xin. Phân tích không cấp quyền sửa baseline/deploy.}}

| Kết luận | Chi tiết |
| --- | --- |
| Có thể triển khai ngay | {{Artifacts không cần re-approval hoặc đã sẵn sàng}} |
| Cần re-approval trước | {{Artifacts cần qua gate nào, bởi ai}} |
| Blocked by Q&A | {{Q&A IDs, owner, due date}} |
| Blocked by Dependency | {{External dependency, timeline}} |
| Recommendation | {{Option khuyến nghị + lý do}} |
| Residual Risk | {{Rủi ro còn lại sau mitigation}} |

## 6. Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
| --- | --- | --- | --- | --- |
| {{Link hoặc Pending}} | Pending | {{Cần chỉ định}} | {{Pending}} | {{Pending}} |

> Chỉ ghi Approve / Request changes / Reject khi có quyết định thực tế đúng phiên bản. Template hoặc AI Review PASS **không** phê duyệt tài liệu sinh ra. Phân tích không cấp quyền sửa baseline/deploy.