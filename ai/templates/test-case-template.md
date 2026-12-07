# Test Case Template — {{Title}}

| Metadata | Giá trị |
| --- | --- |
| Document ID | {{Document ID}} |
| Version | {{Version}} |
| Status | Draft |
| Related Documents | {{ID, link, version và approval evidence của nguồn Requirement/Design}} |
| Domain / Scope | {{Phạm vi}} |
| Owner / Updated | {{Người phụ trách / thời điểm + múi giờ}} |

> Template v2 — Pending Human Approval. Sao chép sang `docs/test/`; thay metadata/placeholder; không ghi đè template. ID là placeholder, không áp chuẩn ID toàn dự án. N/A cần lý do; thiếu thông tin ghi Pending/Q&A. Không dữ liệu thật hoặc secret. Template này **không** phê duyệt tài liệu sinh ra.

Áp dụng [Quality Gates](../quality-gates.md), [Project Rules](../rules/global/project-rules.md §GLOBAL-PROJ-06,08,09,10), [Review Rules](../rules/phases/review-rules.md §PHASE-REVIEW-05,07,08,10), [AI Governance Rules](../rules/global/ai-governance-rules.md §GLOBAL-AI-06,07), [Testing Rules](../rules/testing-rules.md), [Security Rules](../rules/security-rules.md) và [Traceability Matrix](traceability-matrix-template.md).

## 1. Phạm vi & Môi trường

{{Loại unit/integration/E2E; môi trường cô lập, code/build revision, setup và cleanup. Unit test trong Code không chờ gate Test.}}

| Trường | Giá trị |
| --- | --- |
| Test Level | {{Unit / Integration / E2E / Contract / Performance / Security}} |
| Target Artifact | {{Code / API / Migration / Config / Infrastructure}} |
| Environment | {{Local / CI / Staging / Isolated DB / Testcontainers}} |
| Code/Build Revision | {{Commit hash / Tag / Version}} |
| Setup | {{Khởi tạo DB, seed data, mock services, config}} |
| Cleanup | {{Rollback DB, dọn mock, reset state}} |

## 2. Test Cases (lặp mỗi case)

| Thuộc tính | Nội dung |
| --- | --- |
| Test Case ID / Tên | {{ID / Tên mô tả}} |
| Requirement / RD / AC ID | {{ID/link/version}} |
| BD / DD ID | {{ID/link/version}} |
| Code / Automation Reference | {{File/symbol hoặc Pending}} |
| Loại / Mục tiêu / Ưu tiên | {{Theo kế hoạch đã duyệt: Functional/Non-functional, Happy/Negative/Edge, High/Med/Low}} |
| Tiền điều kiện | {{Điều kiện tiên quyết: data state, auth context, config}} |
| Dữ liệu tổng hợp | {{Fixture/reference, không dữ liệu thật hoặc credential}} |
| Cleanup | {{Khôi phục môi trường cô lập}} |

| Bước | Thao tác / Input | Expected Result | Nguồn AC/DD |
| --- | --- | --- | --- |
| {{Số}} | {{Thao tác: API call, UI action, DB state change}} | {{Kết quả từ upstream, không suy từ code: status, response, DB state, event}} | {{AC/DD ID}} |

### 2.1 Test Data Specifications
| Data Set ID | Description | Source | Synthetic Data Rules |
| --- | --- | --- | --- |
| {{DS-xx}} | {{Mô tả bộ data}} | {{Fixture file / Builder / SQL}} | {{Quy tắc generate: unique, referential integrity, no PII}} |

### 2.2 Negative & Edge Cases (bắt buộc cover)
| Test Case ID | Category | Description | Expected Behavior |
| --- | --- | --- | --- |
| {{TC-xx}} | {{Validation / AuthZ / Not Found / Concurrency / Timeout / Boundary}} | {{Mô tả}} | {{Error code, message, state}} |

## 3. Coverage Matrix

{{Link matrix; normal/negative/biên/trạng thái/quyền theo phạm vi yêu cầu.}}

| Requirement / AC / NFR ID | Test Case IDs | Coverage Type | Status |
| --- | --- | --- | --- |
| {{ID}} | {{TC IDs}} | {{Happy / Negative / Edge / Security / Performance}} | {{Covered / Partial / Gap}} |

## 4. Execution Record (chỉ điền khi thực thi được phép)

| Run ID / Thời điểm + Múi giờ | Case ID | Code/Build + Case Version | Environment / Command / Exit Code | Actual Result / Evidence | Kết quả | Defect / Retry Reason |
| --- | --- | --- | --- | --- | --- | --- | --- |
| {{ID}} | {{ID}} | {{Revision}} | {{Giá trị thực tế}} | {{Log đã che dữ liệu hoặc Pending}} | {{PASS/FAIL/BLOCKED/NOT RUN}} | {{Link hoặc N/A}} |

### 4.1 Summary
| Tổng case | PASS | FAIL | BLOCKED | NOT RUN | Pass Rate | Rủi ro còn mở |
| --- | --- | --- | --- | --- | --- | --- |
| {{Số}} | {{Số}} | {{Số}} | {{Số}} | {{Số}} | {{%}} | {{Mô tả}} |

## 5. Review & Human Approval Record

### 5.1 AI Review
| Review ID / Version | Result | Findings | Independent Reviewer / Date |
| --- | --- | --- | --- |
| {{Link / Pending}} | Pending | {{Link}} | {{Reviewer}} |

### 5.2 Human Approval
| Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
| --- | --- | --- | --- |
| Pending | {{Cần chỉ định}} | Pending | Pending |

> Chỉ ghi Approve / Request changes / Reject khi có quyết định thực tế đúng phiên bản. Template hoặc AI Review PASS **không** phê duyệt tài liệu sinh ra. Không sửa expected result để hợp thức hóa kết quả.