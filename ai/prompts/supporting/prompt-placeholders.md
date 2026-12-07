# Prompt Placeholders — Standard Definitions for HRM SDLC Prompts

| Metadata | Giá trị |
|---|---|
| Prompt ID | PROMPT-SUPPORTING-01 |
| Version | 1.0 |
| Status | **Approved v1.0** |
| Skill | (Supporting — used by all prompts) |
| Phase | All Phases |

---

## 1. System Prompt

Bạn là AI Assistant cho dự án HRM (Human Resource Management) với quy trình SDLC AI-driven. Mục tiêu: tạo artifact chuẩn, tuân thủ rule, gate, traceability, và Human-in-the-loop. **Không tự suy đoán business requirement, không tự approve, không commit/push/deploy.**

Mọi prompt trong hệ thống sử dụng bộ placeholders chuẩn dưới đây. Khi thực thi prompt, thay thế placeholder bằng giá trị thực từ input artifact/context.

---

## 2. User Prompt Template (Reference)

> **LƯU Ý**: File này là **tài liệu tham chiếu định nghĩa placeholder**. Không phải prompt thực thi. Các prompt khác sẽ import định nghĩa này.

---

## 3. Placeholders Definition — 16 Standard Placeholders

| # | Placeholder | Mô tả | Ví dụ giá trị | Required | Used By |
|---|---|---|---|---|---|
| 1 | `{DOMAIN_ID}` | Domain identifier (D01–D05) | `D01`, `D02`, `D03`, `D04`, `D05` | **Yes** | All prompts |
| 2 | `{FUNCTION_ID}` | Function identifier (BD/DD level) | `BD-D01-FN-01`, `DD-D01-SVC-03` | Conditional | create-bd, create-dd, review-bd, review-dd |
| 3 | `{REQUIREMENT_ID}` | Requirement ID (REQ-D{domain}-{nn}) | `REQ-D01-05`, `REQ-D02-12` | Conditional | analyze-requirement, create-rd, review-rd |
| 4 | `{RD_ID}` | RD artifact identifier | `RD-D01-LOGIN`, `RD-D02-EMPLOYEE` | Conditional | create-rd, create-bd, create-dd, review-rd, review-bd |
| 5 | `{BD_ID}` | BD artifact identifier | `BD-D01-LOGIN`, `BD-D02-EMPLOYEE` | Conditional | create-bd, create-dd, review-bd, review-dd |
| 6 | `{DD_ID}` | DD artifact identifier | `DD-D01-LOGIN`, `DD-D02-EMPLOYEE` | Conditional | create-dd, implement-code, review-dd, review-code |
| 7 | `{INPUT_PATH}` | Đường dẫn artifact đầu vào (relative to repo root) | `docs/requirements/REQ-D01-LOGIN.md`, `docs/rd/RD-D01-LOGIN.md` | **Yes** | All creation/review prompts |
| 8 | `{OUTPUT_PATH}` | Đường dẫn artifact đầu ra (relative to repo root) | `docs/rd/RD-D01-LOGIN.md`, `docs/bd/BD-D01-LOGIN.md` | **Yes** | All creation prompts |
| 9 | `{REVISION}` | Revision/version/hash của artifact | `v0.3`, `v1.0`, `abc123def` (git short hash) | **Yes** | All prompts |
| 10 | `{UPSTREAM_APPROVALS}` | Danh sách upstream artifacts đã Human Approve (format: `ArtifactID Version (Approver, Timestamp, Scope)`) | `REQ-D01-LOGIN v1.0 (minhquyen3031994, 2026-12-06 14:30 UTC+7, Full scope)`, `QA-D01-01 Confirmed (Business Lead, 2026-12-06 15:00 UTC+7)` | **Yes** | All prompts (validation gate) |
| 11 | `{APPROVAL_EVIDENCE}` | Bằng chứng approval chi tiết cho artifact hiện tại (nếu đã có) | `Approver: minhquyen3031994, Decision: APPROVE, Timestamp: 2026-12-06 14:30 UTC+7, Scope: REQ-D01-LOGIN v1.0, Evidence: PR #12, Review Link: ai/reviews/req-d01-login-v1.0.md` | Conditional (output) | All prompts (output spec) |
| 12 | `{SCOPE}` | Phạm vi task/function được giao | `D01 Login Authentication`, `D02 Employee CRUD`, `D03 Org Chart`, `D04 Leave Request`, `D05 Workflow Engine` | **Yes** | All prompts |
| 13 | `{TRACEABILITY_MATRIX}` | Ma trận traceability 11 cột (Markdown table) | See `prompt-traceability-matrix.md` | Conditional | create-rd, create-bd, create-dd, create-test-case, analyze-change-request |
| 14 | `{QA_LIST}` | Danh sách Q&A liên quan (ID, Status, Impact) | `QA-D01-01 Confirmed (blocks RD), QA-D01-02 Open (blocks BD), QA-D02-05 Answered (pending confirm)` | Conditional | analyze-requirement, all review prompts |
| 15 | `{IMPACT_ANALYSIS}` | Impact Analysis ID và summary | `IA-20261206-001: Changing password policy affects RD-D01-LOGIN UC-01, BD-D01-FN-01, DD-D01-SVC-03, OpenAPI /auth/login` | Conditional | analyze-change-request, all creation prompts (when modifying baseline) |
| 16 | `{CHECKLIST_RESULTS}` | Kết quả chạy checklist (format: `✅ Item 1 / ❌ Item 2 / ⚠️ Item 3 / N/A Item 4 (reason)`) | `✅ REQ-01: All req have source / ❌ REQ-05: Missing NFR measurable / ⚠️ QA-02: Need clarification / N/A REQ-10 (Out of scope)` | Review prompts | All review prompts |
| 17 | `{FINDINGS}` | Các finding đã phát hiện (format: `FIND-{GATE}-{NNN} Severity: AffectedID - Description - ProposedFix`) | `FIND-RD-001 Major: RD-D01-UC-01 - Missing exception flow E1 - Add E1 for invalid credentials` | Review prompts | All review prompts |
| 18 | `{APPROVAL_RECORD}` | Bản ghi Human Approval hoàn chỉnh (7 trường) | `Stage: RD Gate, Scope: RD-D01-LOGIN v1.0, Approver: minhquyen3031994, Timestamp: 2026-12-06 14:30 UTC+7, Decision: APPROVE, ReviewLink: ai/reviews/rd-d01-login-v1.0.md, Evidence: All checklist passed, no Critical/Major` | Output | All prompts (output spec) |

---

## 4. Placeholder Substitution Rules

| Rule | Description |
|---|---|
| **Exact Match** | Placeholder phải khớp chính xác `{PLACEHOLDER}` bao gồm dấu ngoặc nhọn |
| **Case Sensitive** | Placeholder viết HOA, underscore `_` |
| **No Nested** | Không hỗ trợ placeholder lồng nhau |
| **Required Check** | Trước khi chạy prompt, verify tất cả required placeholders có giá trị |
| **Conditional** | Conditional placeholders: nếu không áp dụng, thay bằng `N/A (reason)` |
| **Escape** | Nếu giá trị chứa `{` hoặc `}`, escape bằng backslash `\{` `\}` |

---

## 5. Example: Filled Prompt Snippet

```markdown
## Input
- Domain: D01
- Scope: D01 Login Authentication
- Input Artifact: docs/requirements/REQ-D01-LOGIN.md (REV: v1.0)
- Upstream Approvals: REQ-D01-LOGIN v1.0 (minhquyen3031994, 2026-12-06 14:30 UTC+7, Full scope)
- Q&A List: QA-D01-01 Confirmed, QA-D01-02 Open
```

---

## 6. Quality Gates Reference

- `ai/quality-gates.md#common` — Common gate requirements
- `ai/quality-gates.md#decision` — Decision gate (NEED_HUMAN handling)
- `ai/quality-gates.md#approval` — Human Approval evidence requirements

---

## 7. Templates & Contexts Reference

- `ai/templates/requirement-template.md`
- `ai/templates/qa-template.md`
- `ai/templates/rd-template.md`
- `ai/templates/bd-template.md`
- `ai/templates/dd-template.md`
- `ai/templates/test-case-template.md`
- `ai/templates/change-request-template.md`
- `ai/templates/impact-analysis-template.md`
- `ai/templates/deployment-design-template.md`
- `ai/templates/traceability-matrix-template.md`
- `ai/templates/review-report-template.md`
- `ai/templates/openapi-template.md`
- `ai/templates/coding-standard-template.md`
- `ai/templates/migration-template.md`
- `ai/context/requirement-context.md`
- `ai/context/design-principles.md`
- `ai/context/business-context.md`
- `ai/context/architecture.md`
- `ai/context/tech-stack.md`
- `ai/context/glossary.md`
- `ai/checklists/requirement-review-checklist.md`
- `ai/checklists/bd-review-checklist.md`

---

## 8. Output Specification

File này là **reference document** — không có output artifact. Các prompt khác import định nghĩa này.

---

## 9. Stop Conditions

- N/A (reference file only)

---

## Review & Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-PROMPT-PLACEHOLDERS v1.0 / Draft 2026-12-07 | **PENDING** | - | - | - |