# AI Review Report — Impact Analysis Template

| Metadata | Giá trị |
|---|---|
| Document ID | REVIEW-TEMPLATE-IA |
| Version | 1.0 |
| Status | Complete |
| Target Artifact | `ai/templates/impact-analysis-template.md` |
| Target Version | Updated 2026-12-06 |
| Reviewer | AI Assistant |
| Review Date | 2026-12-06 19:05 UTC+7 |
| Upstream Approval Evidence | Creation Plan (STEP 2) Human Approved |

---

## 1. Phạm vi & Evidence Đầu vào

| Target | Document ID | Version | Path | Upstream Approval |
|---|---|---|---|---|
| Impact Analysis Template | N/A (template) | Updated 2026-12-06 | `ai/templates/impact-analysis-template.md` | Creation Plan Gate 1 |

Gate áp dụng: [Quality Gate - Change](../quality-gates.md#change) (Impact Analysis part), [Analyze Change Request Skill](../skills/analyze-change-request/SKILL.md)

---

## 2. Checklist & Coverage

| IA Requirement | Kết quả | Evidence |
|---|---|---|
| Change Source & Baseline (Trigger, CR/Task Link, Baseline Artifacts, Approval Evidence, Allowed Scope) | ✅ Đạt | Section 1 table |
| Affected-ID Matrix (6 Dimensions: Business/Domain, API/Code, Data/Flyway, Security/Privacy, Test/Traceability, Infra/Deployment/Docs) | ✅ Đạt | Section 2 table với 6 rows |
| N/A requires reason, Unknown → Q&A | ✅ Đạt | Section 2 note: "N/A phải có lý do. Unknown tạo Q&A, không tự ghi không ảnh hưởng" |
| Option Comparison (Business Impact, Technical Impact, Effort, Risk, Compatibility, Rollback Feasibility) | ✅ Đạt | Section 3.1 table |
| Migration Strategy (Phase, Action, Lock, Downtime, Verification, Rollback Trigger) | ✅ Đạt | Section 3.2 table |
| Compatibility Matrix (Current/Target Version, Backward/Forward Compatible, Breaking Changes) | ✅ Đạt | Section 3.3 table |
| Verification & Re-approval Plan (8 steps: Requirement→Q&A→RD→BD→DD→Code→Test→Deployment→Docs) | ✅ Đạt | Section 4 table |
| Conclusion (Can deploy, Need re-approval, Blocked by Q&A, Blocked by Dependency, Recommendation, Residual Risk) | ✅ Đạt | Section 5 table |
| Review & Human Approval Record | ✅ Đạt | Section 6 |

---

## 3. Findings

| Finding ID | Severity | Affected Section | Upstream Kỳ vọng | Thực tế | Tác động | Đề xuất Sửa | Trạng thái |
|---|---|---|---|---|---|---|---|
| FIND-IA-01 | Minor | Section 2 Matrix | Security/Privacy dimension nên tách riêng AuthZ và Data Privacy | Section 2 gộp "Security/Privacy" | Granularity | Tách thành 2 rows: "Security (AuthZ, Crypto, Secrets)" và "Privacy (PII, Retention, Consent)" | Open |
| FIND-IA-02 | Minor | Section 3.2 Migration | Downtime Estimate nên có threshold classification | Section 3.2 Downtime Estimate free text | Decision making | Thêm classification: Zero-downtime / <5min / <30min / >30min (requires maintenance window) | Open |
| FIND-IA-03 | Minor | Section 4 Re-approval | Gate column nên reference specific Quality Gate ID | Section 4 Gate column placeholder free text | Traceability | Thêm mapping: "REQ-Gate, QA-Gate, RD-Gate, BD-Gate, DD-Gate, Code-Gate, Test-Gate, Deploy-Gate" | Open |
| FIND-IA-04 | Minor | Section 5 Conclusion | Residual Risk nên có Mitigation Owner | Section 5 Residual Risk single field | Accountability | Thêm "Mitigation Owner" sub-field | Open |

---

## 4. Kết luận

- **AI Review Result**: **PASS** (4 Minor findings)
- **Readiness**: **Có** — Template comprehensive 6-dimension impact analysis
- **Critical/Major/Minor**: 0 Critical, 0 Major, 4 Minor
- **Human Approval**: Pending

---

## 5. Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-TEMPLATE-IA v1.0 / Template Updated 2026-12-06 | Pending | Unassigned | Pending | Full template review |