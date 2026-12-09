# HRM — Shared Review Standard

| Metadata | Giá trị |
| --- | --- |
| Document ID | HRM-SHARED-REVIEW |
| Version | 1.0 |
| Status | **Approved — Baseline** |
| Source | `ai/quality-gates.md` (Draft), `ai/checklists/*` (11 files), `ai/rules/phases/review-rules.md`, `ai/prompts/review/*`, `ai/templates/review-*.md`, `ai/templates/traceability-matrix-template.md` |
| Related Documents | [Global Rules](global-rules.md), [Technical Standard](technical-standard.md), [Document Standard](document-standard.md), [Phase Standard Structure](phase-standard-structure.md) |

---

## 1. Mục đích

File này là **entry point CORE** cho Review Standard dùng chung. Định nghĩa 12 Quality Gates, 11 Checklists (Thực tế), Severity Definitions, Gate Decision Rules, Finding Classification (MUST FIX / NICE TO HAVE / DEFERRED), và mapping Review↔Prompt↔Skill↔Checklist. Skills status per S2.4 verification: **15 SKILL.md files exist** in `.agents/skills/` — **EXISTS — Pending Human Approval** (Operational Status: UNVERIFIED). **Chỉ liệt kê tham chiếu**, không duplicate checklist chi tiết.

---

## 2. 12 Quality Gates

| Gate | Nguồn | Input | Output | Review Checklist |
| --- | --- | --- | --- | --- |
| **requirement** | `../ai/quality-gates.md#requirement` | Stakeholder need/context | Requirement, Q&A link, coverage, AI Review | `requirement-review-checklist.md` |
| **qa** | `../ai/quality-gates.md#qa` | Requirement reviewed/approved | Q&A, sourced answer, affected IDs, AI Review | `requirement-review-checklist.md` (Part B) |
| **rd** | `../ai/quality-gates.md#rd` | Requirement/Q&A approved | RD, AC/NFR, matrix, review-rd report | `rd-review-checklist.md` |
| **bd** | `../ai/quality-gates.md#bd` | Approved RD, architecture/ADR | Function-driven BD, traceability, review report | `bd-review-checklist.md` (17 categories) |
| **dd** | `../ai/quality-gates.md#dd` | Approved RD/BD, decisions | DD/OpenAPI, data/Flyway design, matrix, review report | `dd-review-checklist.md` |
| **code** | `../ai/quality-gates.md#code` | Approved DD/OpenAPI/upstream | Code/migration/tests, build evidence, matrix, review report | `code-review-checklist.md` |
| **test-case** | `../ai/quality-gates.md#test-case` | Code approved, approved RD/BD/DD | Test Cases, coverage, review report | `test-case-review-checklist.md` |
| **test** | `../ai/quality-gates.md#test` | Approved Code/build, cases/plan | Run records, defects, coverage, result review | `test-result-review-checklist.md` |
| **change** | `../ai/quality-gates.md#change` | Sourced CR/task, baseline | CR proposal, Impact Analysis, reapproval plan, review | `change-impact-review-checklist.md` |
| **deployment-design** | `../ai/quality-gates.md#deployment-design` | Approved RD/NFR, BD/DD/ADR | Design/runbook, matrix, readiness, review report | `deployment-review-checklist.md` |
| **deployment** | `../ai/quality-gates.md#deployment` | Reviewed build, approved design | Release record, health/smoke/migration evidence, post-run review | `deployment-review-checklist.md` |
| **decision** | `../ai/quality-gates.md#decision` | Findings từ gates | Severity classification (Critical/Major/Minor/NEED_HUMAN) | Cross-cutting |

> **Nguồn chi tiết**: `../ai/quality-gates.md` (v1.1 — **Draft — Pending Human Approval** — **DRAFT/NOT APPROVED BASELINE**, UNVERIFIED cho gate definitions).

---

## 3. 11 Checklists (Thực tế)

| Checklist File | Document ID | Version | Status | Gate | Skill Mapping |
| --- | --- | --- | --- | --- | --- |
| `../ai/checklists/common-review-checklist.md` | COMMON-REVIEW-CHECKLIST | 1.0 | **Approved for AI Review** | All (cross-cutting) | All review skills |
| `../ai/checklists/requirement-review-checklist.md` | REQUIREMENT-QA-REVIEW-CHECKLIST | 1.0 | **Approved for AI Review** | Requirement + Q&A | `analyze-requirement`, `review-rd` |
| `../ai/checklists/rd-review-checklist.md` | RD-REVIEW-CHECKLIST | 1.0 | **Approved for AI Review** | RD | `create-rd`, `review-rd` |
| `../ai/checklists/bd-review-checklist.md` | BD-REVIEW-CHECKLIST | 1.0 | **Approved — In AI Review** | BD | `create-bd`, `review-bd` |
| `../ai/checklists/dd-review-checklist.md` | DD-REVIEW-CHECKLIST | 1.0 | **Approved for AI Review** | DD | `create-dd`, `review-dd` |
| `../ai/checklists/code-review-checklist.md` | CODE-REVIEW-CHECKLIST | 1.0 | **Approved for AI Review** | Code | `implement-code`, `review-code` |
| `../ai/checklists/test-case-review-checklist.md` | TEST-CASE-REVIEW-CHECKLIST | 1.0 | **Approved for AI Review** | Test Case | `create-test-case`, `review-test-case` |
| `../ai/checklists/test-result-review-checklist.md` | TEST-RESULT-REVIEW-CHECKLIST | 1.0 | **Approved for AI Review** | Test Execution | `execute-test` |
| `../ai/checklists/deployment-review-checklist.md` | DEPLOYMENT-REVIEW-CHECKLIST | 1.0 | **Approved for AI Review** | Deployment Design + Execution | `create-deployment-design`, `review-deployment-design` |
| `../ai/checklists/change-impact-review-checklist.md` | CHANGE-IMPACT-REVIEW-CHECKLIST | 1.0 | **Approved for AI Review** | Change Impact | `analyze-change-request` |
| `../ai/checklists/traceability-review-checklist.md` | TRACEABILITY-REVIEW-CHECKLIST | 1.0 | **Approved for AI Review** | Cross-cutting | All skills |

> **Note**: File `../ai/checklists/README.md` là hướng dẫn, không phải checklist. `requirement-review-checklist.md` (Part B) là section trong cùng file, không tách biệt. Tổng cộng **11 checklist files** thực tế. Skills mapping tham chiếu `.agents/skills/` — **15 SKILL.md files verified EXISTS per S2.4** — Status: **EXISTS — Pending Human Approval** (Operational Status: UNVERIFIED). Xem Skills Inventory tại `shared/technical-standard.md` §11.1.

---

## 4. Severity Definitions (theo `../ai/quality-gates.md#decision`)

| Severity | Meaning | Gate Decision |
| --- | --- | --- |
| **CRITICAL** | Data loss/exposure, privilege bypass, serious incorrect behavior | **FAIL** |
| **MAJOR** | Missing/incorrect approved requirement, logic or contract blocks next stage | **FAIL** |
| **MINOR** | Presentation/wording issue does not change meaning/block stage | **PASS** (documented impact) |
| **NEED_HUMAN** | Authorized human judgment/answer required; no AI resolution | **FAIL** (blocks until answered) |

> **Quy tắc**: Không hạ severity để vượt gate. Không tự tạo severity mới.

---

## 5. Review Result Values

| Result | Meaning |
| --- | --- |
| **PASS** | Đáp ứng tiêu chí và có đủ Evidence |
| **FAIL** | Không đáp ứng tiêu chí → Fix → Re-review |
| **UNVERIFIED** | Chưa đủ evidence để xác minh tiêu chí; không thể kết luận PASS hoặc FAIL một cách đáng tin cậy; **không được tự suy diễn PASS** |
| **NEED_HUMAN** | Cần Human cung cấp thông tin hoặc quyết định → Block cho đến khi trả lời |
| **N/A** | Tiêu chí không áp dụng, có căn cứ giải thích phù hợp (bắt buộc ghi lý do) |

> **Phân biệt rõ**:
> - **PASS**: Có đủ evidence xác nhận đáp ứng tiêu chí.
> - **FAIL**: Có evidence xác nhận không đáp ứng tiêu chí.
> - **UNVERIFIED**: Chưa đủ evidence để kết luận.
> - **NEED_HUMAN**: Cần Human cung cấp thông tin hoặc quyết định.
> - **N/A**: Tiêu chí không áp dụng, có căn cứ giải thích phù hợp.
>
> **Xử lý UNVERIFIED trong Gate Decision Rules**:
> - Nếu liên quan đến tiêu chí bắt buộc hoặc CORE, **không được kết luận Overall PASS** khi chưa có đủ evidence.
> - Nếu liên quan đến hạng mục không bắt buộc hoặc đã được chấp nhận DEFERRED, ghi nhận rõ giới hạn kiểm chứng và ảnh hưởng.
> - **Không tự chuyển UNVERIFIED thành N/A để đạt PASS**.
> - Giữ nguyên các điều kiện Quality Gate bắt buộc từ tài liệu nguồn.
> - *Lưu ý*: Cách phân loại UNVERIFIED này là **Shared Standard convention đang chờ Human Approval**, không phải Approved Baseline.

---

## 6. Gate Decision Rules

| Rule | Mô tả |
| --- | --- |
| **Overall PASS** | All applicable criteria PASS (Minor remain allowed với impact documented) |
| **Overall FAIL** | Any FAIL hoặc NEED_HUMAN |
| **UNVERIFIED blocks mandatory PASS** | Nếu tiêu chí bắt buộc/CORE là UNVERIFIED → không Overall PASS |
| **Never lower severity** | Không hạ severity hoặc tự tạo threshold |
| **Never use N/A to hide gaps** | N/A phải có lý do hợp lệ |
| **Never infer PASS from percentage** | Phải có evidence cho từng criterion |
| **Common checklist không độc lập gating** | Kết quả đóng góp vào gate decision của checklist chuyên môn |

---

## 6.1 Finding Classification (MUST FIX / NICE TO HAVE / DEFERRED)

Bảng dưới phân loại Finding theo **mức độ ưu tiên xử lý (Fix Priority)**, khác với **Severity (mức độ nghiêm trọng)**.

| Fix Priority | Định nghĩa | Ví dụ / Căn cứ |
| --- | --- | --- |
| **MUST FIX** | Vấn đề ảnh hưởng đến tính đúng đắn, chức năng CORE, bảo mật, Governance, baseline, khả năng sử dụng, hoặc vi phạm điều kiện bắt buộc của Quality Gate. | CRITICAL/MAJOR severity; NEED_HUMAN ảnh hưởng gate bắt buộc; vi phạm MUST-level Rule; Acceptance Criteria bắt buộc bị miss. |
| **NICE TO HAVE** | Cải tiến không ảnh hưởng đáng kể đến mục tiêu hiện tại và **không vi phạm** điều kiện bắt buộc. | MINOR severity không ảnh hưởng tiêu chí bắt buộc; presentation/wording; optimization không block gate. |
| **DEFERRED** | Hạng mục được ghi nhận để xử lý sau, không cản trở mục tiêu hiện tại theo quyết định có thẩm quyền. | Human quyết định Defer; out-of-scope cho phase hiện tại; dependency chưa sẵn sàng. |

**Quy tắc phân biệt Severity vs Fix Priority**:
- **Severity**: Mức độ nghiêm trọng của vấn đề (CRITICAL/MAJOR/MINOR/NEED_HUMAN per `quality-gates.md#decision`).
- **Fix Priority**: Mức độ cần thiết phải xử lý **trước khi tiếp tục** (MUST FIX/NICE TO HAVE/DEFERRED).
- CRITICAL và MAJOR: Thông thường thuộc **MUST FIX**.
- NEED_HUMAN: **Phải giải quyết (MUST FIX)** nếu ảnh hưởng đến điều kiện bắt buộc của Gate.
- MINOR: Có thể thuộc **NICE TO HAVE** nếu không ảnh hưởng đến tiêu chí bắt buộc.
- **Không mặc định mọi MINOR đều được phép PASS** — phải xem xét context gate.
- **Không dùng NICE TO HAVE / DEFERRED để bỏ qua lỗi vi phạm MUST-level Rule hoặc Acceptance Criteria bắt buộc**.
- Không tự thay đổi Severity Definitions hoặc điều kiện Quality Gate hiện có.

> *Lưu ý*: Bảng phân loại này là **Shared Standard convention đang chờ Human Approval (Proposed/Pending)**, chưa được quy định trực tiếp trong tài liệu nguồn.

---

## 7. Review↔Prompt↔Skill↔Checklist Mapping

| Review Skill | Review Prompt | Checklist | Quality Gate |
| --- | --- | --- | --- |
| `review-rd` | `../ai/prompts/review/prompt-review-rd.md` | `requirement-review-checklist.md` (Part B) + `rd-review-checklist.md` | `../ai/quality-gates.md#rd` |
| `review-bd` | `../ai/prompts/review/prompt-review-bd.md` | `bd-review-checklist.md` | `../ai/quality-gates.md#bd` |
| `review-dd` | `../ai/prompts/review/prompt-review-dd.md` | `dd-review-checklist.md` | `../ai/quality-gates.md#dd` |
| `review-code` | `../ai/prompts/review/prompt-review-code.md` | `code-review-checklist.md` | `../ai/quality-gates.md#code` |
| `review-test-case` | `../ai/prompts/review/prompt-review-test-case.md` | `test-case-review-checklist.md` | `../ai/quality-gates.md#test-case` |
| `execute-test` | `../ai/prompts/review/prompt-execute-test.md` | `test-result-review-checklist.md` | `../ai/quality-gates.md#test` |
| `review-deployment-design` | `../ai/prompts/review/prompt-review-deployment-design.md` | `deployment-review-checklist.md` | `../ai/quality-gates.md#deployment-design` |
| `analyze-change-request` | `../ai/prompts/creation/prompt-analyze-change-request.md` | `change-impact-review-checklist.md` | `../ai/quality-gates.md#change` |
| (Cross-cutting) | — | `traceability-review-checklist.md` | `../ai/quality-gates.md#common` |
| (Cross-cutting) | All review prompts | `common-review-checklist.md` | `../ai/quality-gates.md#common` |

> **Nguồn**: `../ai/checklists/README.md` §Integration Mapping.

---

## 8. Review Rules (Key Rules từ `../ai/rules/phases/review-rules.md` v1.3)

| Rule ID | Rule | Level |
| --- | --- | --- |
| PHASE-REVIEW-01 | Creator vs Reviewer Separation: Người tạo artifact (Creator) và người review (Reviewer) **phải khác nhau**. AI Creator ≠ AI Reviewer. Reviewer **KHÔNG** sửa target artifact — chỉ xuất review report. | MUST |
| PHASE-REVIEW-02 | Evidence-Based Review: Review so sánh target artifact với **nguồn upstream đã Approve** và **Quality Gate checklist** tương ứng. Không chỉ kiểm tra hình thức — phải kiểm tra nội dung, logic, traceability, completeness. | MUST |
| PHASE-REVIEW-03 | Finding Format (bắt buộc per `review-report-template.md`): Finding ID, Severity (Critical/Major/Minor/NEED_HUMAN), Affected ID, Upstream Expected, Actual, Impact, Fix Proposal, Status. | MUST |
| PHASE-REVIEW-04 | Severity Definitions (theo `quality-gates.md#decision`): Critical/Major/Minor/NEED_HUMAN với gate decision tương ứng. | MUST |
| PHASE-REVIEW-05 | No Auto Approve: Reviewer **KHÔNG** tự đánh dấu Approved. AI Review PASS ≠ Human Approval. Human Approval cần 7 trường đầy đủ. | MUST |
| PHASE-REVIEW-06 | Failed Findings → Re-review: Finding Critical/Major/NEED_HUMAN → FAIL gate → Fix task riêng → Re-review cả finding cũ + mới. | MUST |
| PHASE-REVIEW-07 | Review Record Format: Lưu tại `ai/reviews/<scope>-<stage>-<revision>.md` với các section bắt buộc. | MUST |
| PHASE-REVIEW-08 | Human Approval Record: Lưu tại `ai/approvals/` hoặc tham chiếu hội thoại/PR. 6 trường bắt buộc. AI không ghi Approve. | MUST |
| PHASE-REVIEW-09 | Gate-Specific Checklists: Mỗi gate dùng checklist tương ứng (Requirement/QA, RD, BD 17 categories, DD, Code, Test Case, Test Execution, Deployment Design, Deployment). | MUST |
| PHASE-REVIEW-10 | Traceability Check in Review: Backward trace, Forward trace, Cross-ref, Matrix 11 cột, No orphan/fake link. | MUST |
| *(Note)* | **Discrepancy Note (S2.5 Resolution)**: Rule source (PHASE-REVIEW-10) states "Matrix 11 cột" but enumerates only 10 items. Template v2 and `shared/document-standard.md` §7 align at **10 columns** (Reserved/Extension removed). Per Conflict Resolution: template as implementable artifact wins. Review uses 10-column matrix per Shared Document Standard. Rule text preserved verbatim; discrepancy acknowledged. | — |
| PHASE-REVIEW-11 | No Default PASS: Empty template, missing upstream approval, blocking unknown, missing evidence → **FAIL**. Không infer PASS. | MUST |
| PHASE-REVIEW-12 | Exception Handling in Review: Rule conflict/exception → Finding NEED_HUMAN → block gate → Human quyết định. | MUST |
| PHASE-REVIEW-13 | Traceability Matrix Version Sync: Mỗi review kiểm tra matrix version đồng bộ upstream/downstream. Version mismatch → FAIL. | MUST |
| PHASE-REVIEW-14 | Scenario Validation: Mỗi review kiểm tra scenario validation (Scenario ID, Input, Expected, Actual, Evidence, Result). Không PASS khi chưa có evidence. | MUST |

---

## 9. Approval Process

| Bước | Hành động | Evidence |
| --- | --- | --- |
| 1 | AI Reviewer review theo checklist, xuất report | Review Report (PASS/FAIL/NEED_HUMAN, findings, evidence) |
| 2 | Nếu PASS → Human Approver review report | Human Decision: Approve / Request Changes / Reject |
| 3 | Human Approver ghi Approval Record | 7 trường: Stage/Scope/Version, Approver, Timestamp+Timezone, Decision, Review Link, Evidence, Accepted Minor |
| 4 | Nếu FAIL/NEED_HUMAN → Fix task riêng → Re-review | New revision, updated traceability, impact check |
| 5 | Independent re-review old findings + new impacts | Continue chỉ sau PASS + Human Approval exact revision |

> **Quy tắc** (GLOBAL-PROJ-07, GLOBAL-AI-08, GLOBAL-CM-08): **Không chuyển phase** khi chưa có AI Review PASS + Human Approval cho artifact phiên bản cụ thể.

---

## 10. Blocker Reporting (Execution Control)

| Rule | Mô tả |
| --- | --- |
| GLOBAL-AI-16 | Timebox 180s cho stuck issue không meaningful progress |
| GLOBAL-AI-17 | Meaningful Progress = xác định nguyên nhân bằng evidence, loại trừ nghi ngờ, sửa lỗi, thực thi tool, giảm failures, tạo/sửa artifact |
| GLOBAL-AI-18 | Early Loop Detection: cùng thao tác fail 2 lần, reasoning lặp 3 lần, tool không thực thi, không đổi file, dependency chặn |
| GLOBAL-AI-19 | Mandatory Blocker Report theo `../ai/templates/blocker-report-template.md`, lưu `../ai/blockers/BLOCKER-YYYYMMDD-NNN.md` |
| GLOBAL-AI-20 | Stop & Recovery: bảo toàn trạng thái, checkpoint, rollback guidance; KHÔNG tự rollback/commit/push |
| GLOBAL-AI-24 | Mandatory Stop: quá 180s không progress → dừng, bảo toàn, tạo blocker report, chờ Human Decision |

---

## 11. Trạng thái Baseline (tại 2026-12-09)

| Artifact | Version | Status |
| --- | --- | --- |
| quality-gates.md | 1.1 | **Draft — Pending Human Approval** |
| 11 checklists | 1.0 | **Approved for AI Review** (chờ Human Approval baseline) |
| review-rules.md | 1.3 | **Approved — In AI Review** (Human Approved 2026-12-06 UTC+7 for AI Review; v1.3 includes PHASE-REVIEW-13,14 fixes; pending Independent Review + Human Approval baseline) |
| review prompts (7) | various | **Active** |
| review templates (3) | various | **Pending Human Approval** |
| traceability-matrix-template.md | v1 | **Pending Human Approval** |

---

## 12. Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
| --- | --- | --- | --- | --- |
| Independent Re-review S2.6 / 0.1 | **APPROVE S2.6** | Project Owner | 2026-12-10 Asia/Tokyo | All 5 MUST FIX verified resolved; UNVERIFIED added, Finding Classification added, Skills Status aligned with S2.4, Prompt path verified, Traceability Matrix discrepancy acknowledged; Baseline protected; Ready for Human Approval |
