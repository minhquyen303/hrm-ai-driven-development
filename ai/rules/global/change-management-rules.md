# Change Management Rules — HRM

| Metadata | Giá trị |
|---|---|
| Document ID | GLOBAL-CM |
| Version | 1.1 |
| Status | **Approved — In AI Review** |
| Related Documents | `ai/rules/README.md`, `ai/rules/global/project-rules.md`, `ai/rules/global/documentation-rules.md`, `ai/rules/phases/requirement-rules.md`, `ai/rules/phases/rd-rules.md`, `ai/rules/phases/bd-rules.md`, `ai/rules/phases/dd-rules.md`, `ai/rules/phases/coding-rules.md`, `ai/rules/phases/testing-rules.md`, `ai/rules/phases/deployment-rules.md`, `ai/templates/change-request-template.md`, `ai/templates/impact-analysis-template.md`, `ai/quality-gates.md#change`, `ai/context/decision-log.md` |

---

## Mục đích

Định nghĩa quy trình quản lý thay đổi (Change Management) cho baseline đã duyệt: Change Request, Impact Analysis, re-approval, regression test, baseline update.

---

## Rules

| Rule ID | Rule | Level | Reason | Verification Method |
|---|---|---|---|---|
| GLOBAL-CM-01 | **Không tự sửa baseline đã Approve**: Mọi thay đổi đối với artifact đã Human Approve (Requirement, Q&A, RD, BD, DD, Code, Test, Deployment Design) phải qua Change Request (CR) + Impact Analysis + Human Approve. Không "sửa rồi xin duyệt sau". | MUST | Baseline integrity; project-rules.md GLOBAL-PROJ-06; change-management-rules.md GLOBAL-CM-05 | CR exists for every baseline change; git commit links CR ID |
| GLOBAL-CM-02 | **Change Request (CR) bắt buộc** cho mọi thay đổi nghiệp vụ, thiết kế, API, schema, config, process. CR dùng template `ai/templates/change-request-template.md`: lý do/nguồn, baseline version, artifact/domain affected, Q&A linkage, re-approval plan. | MUST | Traceability; change-request-template.md | CR file exists at `docs/cr/` với required fields |
| GLOBAL-CM-03 | **Impact Analysis (IA) bắt buộc** trước khi sửa baseline. IA dùng template `ai/templates/impact-analysis-template.md`: 8 chiều (Business, API, Data/Schema, Security, Test, Infra/Deployment, Docs, Dependency). Phân tích: risk, compatibility, migration strategy, verification, re-approval need. | MUST | Risk mitigation; impact-analysis-template.md; quality-gates.md#change | IA file exists; covers all 8 dimensions; risk rated |
| GLOBAL-CM-04 | **Human phê duyệt phạm vi thay đổi** trước khi implement. Approver: Project Owner / Tech Lead / Domain Owner tùy scope. Approval record: approver, decision, timestamp/timezone, scope, CR/IA reference. | MUST | Governance; review-rules.md PHASE-REVIEW-08; change-request-template.md | Approval record at `ai/approvals/` or linked PR/conversation |
| GLOBAL-CM-05 | **Cập nhật artifact bị ảnh hưởng theo thứ tự phụ thuộc**: Requirement → Q&A → RD → BD → DD → Code → Test → Deployment Design. Không skip phase. Mỗi artifact cập nhật phải review lại (AI Review + Human Approve) cho phiên bản mới. **Exception**: Minor typo/format change (không đổi meaning/logic): AI Review only, Human Approve via lightweight record (no full re-review). | MUST | Consistency; development-workflow.md; FIND-RULES-011 resolution | Artifact version increment; review record for each updated artifact; minor change exception documented |
| GLOBAL-CM-06 | **Independent Review**: Reviewer phải khác với Creator của artifact bị sửa. Reviewer chỉ xuất report (finding, severity, fix proposal), **KHÔNG sửa target**. FAIL → fix task riêng → re-review. | MUST | Separation of concerns; review-rules.md | Review report: reviewer ≠ creator; no target edit by reviewer |
| GLOBAL-CM-07 | **Regression Test** bắt buộc cho thay đổi ảnh hưởng Code/Test/Schema/API. Chạy test suite liên quan (unit, integration, E2E per testing-rules.md). Kết quả: PASS/FAIL/BLOCKED. FAIL → fix → re-test. Không skip test lỗi, không đổi expected result để pass. | MUST | Quality; testing-rules.md; quality-gates.md#test | Test run record: command, env, result, evidence; no skip/change expected |
| GLOBAL-CM-08 | **Cập nhật Traceability Matrix** cho mọi artifact bị ảnh hưởng. Forward/backward links phải đúng phiên bản mới. Orphan link → FAIL gate. | MUST | Traceability; project-rules.md GLOBAL-PROJ-08; traceability-matrix-template.md | Matrix updated; no orphan; bidirectional check passes |
| GLOBAL-CM-09 | **Decision Log**: Mọi thay đổi baseline phải ghi `DEC-{number}` vào `ai/context/decision-log.md`: Decision, Reason, Source, Status, Approver/Date. Superseded decision giữ lịch sử. | MUST | Audit trail; decision-log.md format | Decision log entry exists for each baseline change |
| GLOBAL-CM-10 | **Versioning**: Artifact version tăng theo semantic: `v0.x` (draft), `v1.0` (first approved), `v1.1` (minor change), `v2.0` (breaking change). Version chỉ tăng khi có Human Approve. AI Review PASS ≠ version bump. | MUST | Version control; requirement-context.md §7.3 | Version in frontmatter matches approval history |
| GLOBAL-CM-11 | **Không tiếp tục dựa vào approval cũ** cho nội dung đã đổi. Khi phát hiện tác động mới (new finding, new Q&A, new dependency), cập nhật IA, mở rộng phạm vi review, xin re-approval cho phần ảnh hưởng. | MUST | Current baseline; project-rules.md GLOBAL-PROJ-07; change-management-rules.md GLOBAL-CM-05 | IA updated; review scope expanded; re-approval obtained |
| GLOBAL-CM-12 | **Rollback Plan** bắt buộc cho thay đổi Schema (Flyway), Deployment, Config production. Plan: trigger condition, steps, owner, verification, communication. Test rollback trên env隔离 trước khi apply prod. | MUST | Disaster recovery; deployment-rules.md; database-rules.md | Rollback plan documented; tested on staging/test env |

---

## Exceptions

| Exception ID | Rule ID | Lý do | Phạm vi | Thời hạn | Approver / Ngày | Status |
|---|---|---|---|---|---|---|
| (none) | — | — | — | — | — | — |

---

## Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-GLOBAL-CM v1.0 / Draft 2026-12-06 | **APPROVE RULES FOR REVIEW** | minhquyen3031994 | 2026-12-06 14:30 UTC+7 | Approved for AI Review with 15 other rule files |
| REVIEW-GLOBAL-CM v1.1 / Fix FIND-RULES-011 | **FIX APPLIED** | AI Reviewer | 2026-12-06 16:25 UTC+7 | GLOBAL-CM-05: added minor change exception clause |

> **Versioning per** `change-management-rules.md` GLOBAL-CM-10: Version chỉ tăng khi có Human Approve. AI Review PASS ≠ version bump.