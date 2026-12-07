# Review Rules — HRM

| Metadata | Giá trị |
|---|---|
| Document ID | PHASE-REVIEW |
| Version | 1.3 |
| Status | **Approved — In AI Review** |
| Related Documents | `ai/rules/README.md`, `ai/rules/global/ai-governance-rules.md`, `ai/rules/global/documentation-rules.md`, `ai/rules/global/change-management-rules.md`, `ai/templates/review-report-template.md`, `ai/templates/traceability-matrix-template.md`, `ai/quality-gates.md#decision`, `ai/quality-gates.md` (all gates), `ai/checklists/` (all checklists) |

---

## Mục đích

Định nghĩa quy trình **Review** áp dụng cho mọi gate (Requirement, Q&A, RD, BD, DD, Code, Test Case, Test Execution, Deployment Design, Deployment): creator/reviewer separation, evidence-based review, finding format, re-review, Human decision.

---

## Rules

| Rule ID | Rule | Level | Reason | Verification Method |
|---|---|---|---|---|
| PHASE-REVIEW-01 | **Creator vs Reviewer Separation**: Người tạo artifact (Creator) và người review (Reviewer) **phải khác nhau**. AI Creator ≠ AI Reviewer. Human Creator ≠ Human Reviewer. Reviewer **KHÔNG** sửa target artifact — chỉ xuất review report. | MUST | Quality-gates.md; ai-governance-rules.md GLOBAL-AI-07 | Review record: creator ≠ reviewer; no edit by reviewer on target |
| PHASE-REVIEW-02 | **Evidence-Based Review**: Review so sánh target artifact với **nguồn upstream đã Approve** (Requirement, Q&A, RD, BD, DD, OpenAPI, Migration, Coding Standard) và **Quality Gate checklist** tương ứng. Không chỉ kiểm tra hình thức (heading count, format, số lượng section) — phải kiểm tra nội dung, logic, traceability, completeness. | MUST | Quality-gates.md (all gates); review-report-template.md | Review report: findings reference upstream source + gate checklist item |
| PHASE-REVIEW-03 | **Finding Format** (bắt buộc per `ai/templates/review-report-template.md` §3): Finding ID (`FIND-{GATE}-{NNN}`), Severity (Critical/Major/Minor/NEED_HUMAN per quality-gates.md#decision), Affected ID (artifact section/symbol), Upstream Expected (requirement/design spec), Actual (target artifact content), Impact (business/technical/risk), Fix Proposal (cụ thể, actionable), Status (Open/Fixed/Verified/Closed). | MUST | Review-report-template.md; quality-gates.md#decision | Review report: all findings have 8 fields; severity per gate definition |
| PHASE-REVIEW-04 | **Severity Definitions** (theo `quality-gates.md#decision`): **Critical** = Data loss/exposure, privilege bypass, serious incorrect behavior → FAIL. **Major** = Missing/incorrect approved requirement, logic or contract blocks next stage → FAIL. **Minor** = Presentation/wording issue, không đổi meaning/block stage → state handling (có thể remain với impact doc). **NEED_HUMAN** = Cần Human judgment/answer, không AI resolve → block gate cho đến khi answered/re-reviewed. | MUST | Quality-gates.md#decision; consistency | Finding severity matches definition; gate result per severity |
| PHASE-REVIEW-05 | **No Auto Approve**: Reviewer **KHÔNG** tự đánh dấu Approved. AI Review PASS ≠ Human Approval. Human Approval cần: Approver (người có thẩm quyền), Decision (Approve/Request Changes/Reject), Timestamp/Timezone, Scope (artifact ID + version), Review Link, Evidence, Accepted Minor/conditions. Thiếu evidence → Pending. | MUST | Sdlc-rules.md §5; ai-governance-rules.md GLOBAL-AI-07 | Approval record: all 7 fields present; no auto-approve |
| PHASE-REVIEW-06 | **Failed Findings → Re-review**: Finding Critical/Major/NEED_HUMAN → FAIL gate → Fix task riêng (revision mới) → Reviewer re-review **cả finding cũ + finding mới** → PASS → Human Approve. Reviewer không sửa target. Fix task có thể do Creator hoặc assignee khác làm. | MUST | Quality-gates.md#failure; change-management-rules.md | Re-review report: old findings verified; new findings checked |
| PHASE-REVIEW-07 | **Review Record Format**: Lưu tại `ai/reviews/<scope>-<stage>-<revision>.md` (ví dụ: `review-rd-d01-auth-v0.1.md`). Nội dung: Scope/artifact/revision, Approved upstream inputs (ID, version, approval evidence), Checklist coverage, Findings (theo Rule PHASE-REVIEW-03), Fixes/Open questions, Readiness (PASS/FAIL/NEED_HUMAN), Design-Ready/Release-Ready assessment. | MUST | Review-report-template.md; review-rules.md PHASE-REVIEW-07 | Review file exists at path; all sections populated |
| PHASE-REVIEW-08 | **Human Approval Record**: Lưu tại `ai/approvals/` hoặc tham chiếu hội thoại/PR truy xuất được. Nội dung: Stage/Scope/Version, Approver thực tế, Timestamp/Timezone, Decision, Review Link, Evidence. **Thiếu evidence → Pending**. AI không ghi Approve. | MUST | Sdlc-rules.md §5; ai-governance-rules.md GLOBAL-AI-06 | Approval record: all 6 fields; approver có thẩm quyền thực tế |
| PHASE-REVIEW-09 | **Gate-Specific Checklists**: Mỗi gate dùng checklist tương ứng: Requirement/Q&A → `requirement-review-checklist.md`, RD → `requirement-review-checklist.md` (RD section), BD → `bd-review-checklist.md` (17 categories), DD → `quality-gates.md#dd` checklist, Code → `quality-gates.md#code` checklist, Test Case → `test-case-template.md` **validation rules & structure** (không có review section riêng), Test Execution → `quality-gates.md#test` checklist, Deployment Design → `deployment-design-template.md` readiness checklist, Deployment → `quality-gates.md#deployment` checklist. | MUST | Quality-gates.md (all gates); checklists/; FIND-RULES-014 resolution | Review report: checklist referenced; all items evaluated |
| PHASE-REVIEW-10 | **Traceability Check in Review**: Reviewer phải verify: Backward trace (target → upstream approved), Forward trace (target → downstream placeholder Pending), Cross-ref (Q&A → affected artifact), Matrix completeness (11 columns), No orphan link, No fake link. Traceability finding → NEED_HUMAN nếu ambiguous. | MUST | Sdlc-rules.md §3; traceability-matrix-template.md | Review finding: traceability gaps identified |
| PHASE-REVIEW-11 | **No Default PASS**: Empty template, missing upstream approval, blocking unknown, missing evidence → **FAIL** (không PASS). Không infer PASS từ im lặng, CI green, template approval. PASS yêu cầu: sufficient evidence/coverage through current gate, no Critical/Major/blocking unknown. Minor có thể remain với impact documented. NEED_HUMAN không bao giờ bypass PASS/Human Approval. | MUST | Quality-gates.md#decision; ai-governance-rules.md GLOBAL-AI-08 | Gate result: FAIL if any blocking condition; PASS only with evidence |
| PHASE-REVIEW-12 | **Exception Handling in Review**: Nếu phát hiện rule conflict, exception request, hoặc deviation cần Human judgment → Finding NEED_HUMAN → block gate → Human quyết định (Approve exception / Reject / Defer) → cập nhật rule file (Exceptions section) → re-review. Exception record: Exception ID, Rule ID, Reason, Scope, Expiry, Approver/Date, Status. | MUST | Rules exceptions section; change-management-rules.md | Finding NEED_HUMAN for exception; exception record updated post-decision |
| PHASE-REVIEW-13 | **Traceability Matrix Version Sync**: Mỗi review phải kiểm tra traceability matrix version đồng bộ giữa artifact hiện tại và upstream/downstream. Matrix version phải ghi rõ trong artifact frontmatter (Matrix Version). Nếu upstream matrix version thay đổi → phải cập nhật downstream matrix hoặc ghi NEED_HUMAN. Version mismatch → FAIL gate. | MUST | documentation-rules.md GLOBAL-DOC-06; traceability-matrix-template.md; quality-gates.md | Review finding: matrix version match across artifacts; frontmatter has Matrix Version field |
| PHASE-REVIEW-14 | **Scenario Validation**: Mỗi review phải kiểm tra scenario validation. Scenario phải có: Scenario ID, Input, Expected Behavior, Actual Assessment, Evidence, Result. Cho phép Manual Scenario Validation có bằng chứng nếu Review Plan không bắt buộc tự động hóa. **Không báo PASS khi chưa có evidence**. Scenario chưa kiểm chứng phải đánh dấu UNVERIFIED hoặc BLOCKED. Không yêu cầu framework tự động hóa phức tạp trong Phase 0. | MUST | quality-gates.md (all gates); review-report-template.md; review-plan (nếu có) | Review finding: scenario validation table populated with all 6 fields; UNVERIFIED/BLOCKED status for untested scenarios; PASS only with evidence |

---

## Exceptions

| Exception ID | Rule ID | Lý do | Phạm vi | Thời hạn | Approver / Ngày | Status |
|---|---|---|---|---|---|---|
| (none) | — | — | — | — | — | — |

---

## Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-PHASE-REVIEW v1.0 / Draft 2026-12-06 | **APPROVE RULES FOR REVIEW** | minhquyen3031994 | 2026-12-06 14:30 UTC+7 | Approved for AI Review with 15 other rule files |
| REVIEW-PHASE-REVIEW v1.1 / Fix FIND-RULES-014 | **FIX APPLIED** | AI Reviewer | 2026-12-06 17:00 UTC+7 | PHASE-REVIEW-09: Test Case references test-case-template.md validation rules (not review section) |
| REVIEW-PHASE-REVIEW v1.2 / CR-2026-12-07-001 | **PENDING HUMAN APPROVAL** | Pending | Pending | Add PHASE-REVIEW-13 (Traceability Matrix Version Sync) per Remediation Plan |
| REVIEW-PHASE-REVIEW v1.3 / FIND-RULES-v2-004 | **FIX APPLIED** | AI Reviewer | 2026-12-07 UTC+7 | Add PHASE-REVIEW-14 (Scenario Validation) per Human Decision on FIND-RULES-v2-004 |

> **Versioning per** `change-management-rules.md` GLOBAL-CM-10: Version chỉ tăng khi có Human Approve. AI Review PASS ≠ version bump.