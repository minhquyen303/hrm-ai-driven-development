# HRM — Review Checklists Index

| Document ID | File | Version | Status | Gate | Skill Mapping |
|---|---|---|---|---|---|
| COMMON-REVIEW-CHECKLIST | `common-review-checklist.md` | 1.0 | **Approved for AI Review** | All Gates (Cross-cutting) | All review skills |
| REQUIREMENT-QA-REVIEW-CHECKLIST | `requirement-review-checklist.md` | 1.0 | **Approved for AI Review** | Requirement + Q&A | `analyze-requirement`, `review-rd` |
| RD-REVIEW-CHECKLIST | `rd-review-checklist.md` | 1.0 | **Approved for AI Review** | RD | `create-rd`, `review-rd` |
| BD-REVIEW-CHECKLIST | `bd-review-checklist.md` | 1.0 | **Approved — In AI Review** | BD | `create-bd`, `review-bd` |
| DD-REVIEW-CHECKLIST | `dd-review-checklist.md` | 1.0 | **Approved for AI Review** | DD | `create-dd`, `review-dd` |
| CODE-REVIEW-CHECKLIST | `code-review-checklist.md` | 1.0 | **Approved for AI Review** | Code | `implement-code`, `review-code` |
| TEST-CASE-REVIEW-CHECKLIST | `test-case-review-checklist.md` | 1.0 | **Approved for AI Review** | Test Case | `create-test-case`, `review-test-case` |
| TEST-RESULT-REVIEW-CHECKLIST | `test-result-review-checklist.md` | 1.0 | **Approved for AI Review** | Test Execution | `execute-test` |
| DEPLOYMENT-REVIEW-CHECKLIST | `deployment-review-checklist.md` | 1.0 | **Approved for AI Review** | Deployment Design + Execution | `create-deployment-design`, `review-deployment-design` |
| CHANGE-IMPACT-REVIEW-CHECKLIST | `change-impact-review-checklist.md` | 1.0 | **Approved for AI Review** | Change Impact | `analyze-change-request` |
| TRACEABILITY-REVIEW-CHECKLIST | `traceability-review-checklist.md` | 1.0 | **Approved for AI Review** | Cross-cutting | All skills |

---

## Checklist Standard Structure

Mỗi checklist tuân thủ cấu trúc chuẩn:

1. **Document ID, Version, Status** — Metadata
2. **Objective** — Mục đích checklist
3. **Review Scope** — Phạm vi áp dụng
4. **Required Inputs** — Input artifacts cần có
5. **Reference Sources** — Rules, Templates, Quality Gates tham chiếu
6. **Applicability** — Áp dụng cho domain/artifact nào
7. **Review Criteria** — Bảng tiêu chí chi tiết (Check ID, Category, Criteria, Applicability, Reference, Verification Method, Expected Evidence, Severity)
8. **Result & Severity Definition** — PASS/FAIL/NEED_HUMAN/N/A, CRITICAL/MAJOR/MINOR/SUGGESTION
9. **Evidence Requirements** — Bằng chứng cần thiết
10. **Review Output** — Report format
11. **Handoff & Approval** — Review Record + Human Approval Record

---

## Severity Definitions (per `ai/quality-gates.md#decision`)

| Severity | Meaning | Gate Decision |
|---|---|---|
| **CRITICAL** | Data loss/exposure, privilege bypass, serious incorrect behavior | FAIL |
| **MAJOR** | Missing/incorrect approved requirement, logic or contract blocks next stage | FAIL |
| **MINOR** | Presentation/wording issue does not change meaning/block stage | PASS (documented) |
| **NEED_HUMAN** | Authorized human judgment/answer required; no AI resolution | FAIL (blocks until answered) |

---

## Review Result Values

| Result | Meaning |
|---|---|
| **PASS** | Đáp ứng tiêu chí và có đủ Evidence |
| **FAIL** | Không đáp ứng tiêu chí |
| **NEED_HUMAN** | Cần Human judgment/answer |
| **N/A** | Không áp dụng và có lý do hợp lệ |

---

## Gate Decision Rules

- **Overall PASS**: All applicable criteria PASS (Minor remain allowed with impact documented)
- **Overall FAIL**: Any FAIL or NEED_HUMAN
- **NEVER** lower severity or invent thresholds
- **NEVER** use N/A to hide gaps
- **NEVER** infer PASS from percentage — must have evidence for each criterion

---

## Integration Mapping: Review Skill ↔ Prompt ↔ Checklist

| Review Skill | Review Prompt | Checklist | Quality Gate |
|---|---|---|---|
| `review-rd` | `prompt-review-rd.md` | `requirement-review-checklist.md` (Phần B) + `rd-review-checklist.md` | `quality-gates.md#rd` |
| `review-bd` | `prompt-review-bd.md` | `bd-review-checklist.md` | `quality-gates.md#bd` |
| `review-dd` | `prompt-review-dd.md` | `dd-review-checklist.md` | `quality-gates.md#dd` |
| `review-code` | `prompt-review-code.md` | `code-review-checklist.md` | `quality-gates.md#code` |
| `review-test-case` | `prompt-review-test-case.md` | `test-case-review-checklist.md` | `quality-gates.md#test-case` |
| `execute-test` | `prompt-execute-test.md` | `test-result-review-checklist.md` | `quality-gates.md#test` |
| `review-deployment-design` | `prompt-review-deployment-design.md` | `deployment-review-checklist.md` | `quality-gates.md#deployment-design` |
| `analyze-change-request` | `prompt-analyze-change-request.md` | `change-impact-review-checklist.md` | `quality-gates.md#change` |
| (Cross-cutting) | — | `traceability-review-checklist.md` | `quality-gates.md#common` |
| (Cross-cutting) | All review prompts | `common-review-checklist.md` | `quality-gates.md#common` |

---

## Common Checklist Usage

`common-review-checklist.md` được sử dụng **kết hợp** với checklist chuyên môn của từng gate. Kết quả PASS/FAIL/NEED_HUMAN của Common checklist đóng góp vào gate decision.

---

## File Naming Convention

```
{gate-name}-review-checklist.md
```

Examples:
- `requirement-review-checklist.md` (Requirement + Q&A)
- `rd-review-checklist.md` (RD)
- `bd-review-checklist.md` (BD)
- `dd-review-checklist.md` (DD)
- `code-review-checklist.md` (Code)
- `test-case-review-checklist.md` (Test Case)
- `test-result-review-checklist.md` (Test Execution Result)
- `deployment-review-checklist.md` (Deployment Design + Execution)
- `change-impact-review-checklist.md` (Change Request + Impact Analysis)
- `traceability-review-checklist.md` (Cross-cutting Traceability)
- `common-review-checklist.md` (Common for all gates)

---

## Status Tracking

| Checklist | Created | AI Review | Human Approval | Baseline |
|---|---|---|---|---|
| common-review-checklist.md | ✅ 2026-12-07 | ✅ **PASS** (2026-12-07) | ⏳ Pending | ⏳ |
| requirement-review-checklist.md | ✅ 2026-12-07 (updated) | ✅ **PASS** (2026-12-07) | ⏳ Pending | ⏳ |
| rd-review-checklist.md | ✅ 2026-12-07 | ✅ **PASS** (2026-12-07) | ⏳ Pending | ⏳ |
| bd-review-checklist.md | ✅ Existing | ✅ **PASS** (2026-12-07) | ⏳ Pending | ⏳ |
| dd-review-checklist.md | ✅ 2026-12-07 | ✅ **PASS** (2026-12-07) | ⏳ Pending | ⏳ |
| code-review-checklist.md | ✅ 2026-12-07 | ✅ **PASS** (2026-12-07) | ⏳ Pending | ⏳ |
| test-case-review-checklist.md | ✅ 2026-12-07 | ✅ **PASS** (2026-12-07) | ⏳ Pending | ⏳ |
| test-result-review-checklist.md | ✅ 2026-12-07 | ✅ **PASS** (2026-12-07) | ⏳ Pending | ⏳ |
| deployment-review-checklist.md | ✅ 2026-12-07 | ✅ **PASS** (2026-12-07) | ⏳ Pending | ⏳ |
| change-impact-review-checklist.md | ✅ 2026-12-07 | ✅ **PASS** (2026-12-07) | ⏳ Pending | ⏳ |
| traceability-review-checklist.md | ✅ 2026-12-07 | ✅ **PASS** (2026-12-07) | ⏳ Pending | ⏳ |

---

## Next Steps

1. **Human Approval Gate 1**: Review và approve creation plan (DONE)
2. **STEP 3**: Create/Update checklist files (DONE — 11 files)
3. **Human Approval Gate 2**: Approve checklists for AI Review (DONE — 2026-12-07)
4. **STEP 4 — AI Review**: Tự review từng checklist theo `review-rules.md` (DONE — 2026-12-07, 11/11 PASS)
5. **Human Approval Gate 3**: Approve checklists for use in SDLC gates (Baseline) — **CURRENT**
6. **Integration**: Update Review Prompts để reference đúng checklist paths
7. **Dry Run**: Test checklists với simulation scenarios