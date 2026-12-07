# Review Report Template — HRM

| Metadata | Giá trị |
|---|---|
| Document ID | REVIEW-REPORT-TEMPLATE |
| Version | 1.0 |
| Status | **Approved — In AI Review** |
| Related Documents | `ai/rules/phases/review-rules.md`, `ai/rules/global/change-management-rules.md`, `ai/quality-gates.md`, `ai/checklists/` (all) |

---

## 1. Mục đích

Template bắt buộc cho **mọi Review Report** (AI Review và Human Review) tại mọi gate: Requirement, Q&A, RD, BD, DD, Code, Test Case, Test Execution, Deployment Design, Deployment.

Reviewer **KHÔNG** sửa target artifact — chỉ xuất report này.

---

## 2. Report Structure

```markdown
# Review Report — {Gate} — {Scope}

| Metadata | Giá trị |
|---|---|
| Review ID | REVIEW-{GATE}-{SCOPE}-{REVISION}-{YYYYMMDD} |
| Gate | Requirement / Q&A / RD / BD / DD / Code / Test Case / Test Execution / Deployment Design / Deployment |
| Target Artifact | {Artifact ID} v{version} (path) |
| Upstream Approved Inputs | List: {Artifact ID} v{version} — approval evidence |
| Reviewer | {AI Reviewer / Human Reviewer Name} |
| Review Date | {YYYY-MM-DD HH:mm UTC+7} |
| Review Type | AI Review / Human Review / Re-review |
| Status | PASS / FAIL / NEED_HUMAN |

---

## 1. Checklist Coverage

| Checklist | Source | Items Total | Items Evaluated | Items PASS | Items FAIL | Items NEED_HUMAN |
|---|---|---|---|---|---|---|
| {checklist-name} | {path} | {N} | {N} | {N} | {N} | {N} |

> Tham chiếu checklist tương ứng per `phases/review-rules.md` PHASE-REVIEW-09.

---

## 2. Findings

### Finding Format (BẮT BUỘC per PHASE-REVIEW-03)

| Field | Description | Example |
|---|---|---|
| **Finding ID** | `FIND-{GATE}-{NNN}` (sequential per review) | `FIND-RD-001` |
| **Severity** | Critical / Major / Minor / NEED_HUMAN (per quality-gates.md#decision) | Major |
| **Affected ID** | Artifact section/symbol/location | `RD-D01-AUTH > UC-D01-01 > Main Flow step 3` |
| **Upstream Expected** | Requirement/design spec từ artifact upstream đã approve | `AC-D01-01: Given valid credentials When login Then JWT issued` |
| **Actual** | Nội dung thực tế trong target artifact | `Main Flow step 3: "System validates password" — missing JWT issuance` |
| **Impact** | Business/technical/risk impact | `Block BD API design; Test Case cannot define expected result` |
| **Fix Proposal** | Cụ thể, actionable | `Add step 3.1: "System issues JWT with 30min TTL per DEC-103"` |
| **Status** | Open / Fixed / Verified / Closed | Open |

### Findings Table

| Finding ID | Severity | Affected ID | Upstream Expected | Actual | Impact | Fix Proposal | Status |
|---|---|---|---|---|---|---|---|
| FIND-{GATE}-001 | Critical/Major/Minor/NEED_HUMAN | ... | ... | ... | ... | ... | Open |
| FIND-{GATE}-002 | ... | ... | ... | ... | ... | ... | Open |

---

## 3. Fixes & Open Questions

### Fixes (nếu re-review)

| Finding ID | Fix Applied | Verification | Verified By | Date |
|---|---|---|---|---|
| FIND-{GATE}-001 | Added step 3.1 per proposal | Verified against AC-D01-01 | Reviewer | 2026-12-06 |

### Open Questions (NEED_HUMAN)

| Finding ID | Question | Options | Recommendation | Decision Pending From |
|---|---|---|---|---|
| FIND-{GATE}-003 | Unknown email handling? | A: 401 / B: 404 / C: Generic 401 | A (security) | Security Lead |

---

## 4. Traceability Verification (PHASE-REVIEW-10)

| Check | Result | Evidence |
|---|---|---|
| Backward trace (target → upstream approved) | PASS/FAIL | All RD IDs map to REQ + Q&A Confirmed |
| Forward trace (target → downstream placeholder) | PASS/FAIL | BD column = Pending (not created) |
| Cross-ref (Q&A → affected artifact) | PASS/FAIL | QA-D01-01 → RD-D01-AUTH, BD-D01-FN-01 |
| Matrix completeness (11 columns) | PASS/FAIL | All 11 columns populated |
| No orphan link | PASS/FAIL | No RD ID without REQ source |
| No fake link | PASS/FAIL | All links reference existing artifacts |

---

## 5. Readiness Assessment

| Gate | Criteria | Result |
|---|---|---|
| **Design-Ready** (RD/BD/DD) | Spec complete, implementable without guessing, no Critical/Major | PASS/FAIL/NEED_HUMAN |
| **Release-Ready** (Code/Test/Deployment) | All tests PASS, no Critical/Major defect, monitoring verified | PASS/FAIL/NEED_HUMAN |

---

## 6. Review Conclusion

| Overall Result | PASS / FAIL / NEED_HUMAN |
|---|---|
| **PASS** | No Critical/Major/NEED_HUMAN; Minor có thể remain với impact documented |
| **FAIL** | Có ≥1 Critical hoặc Major hoặc NEED_HUMAN |
| **NEED_HUMAN** | Có finding NEED_HUMAN chưa resolved |

### Conditions for PASS (nếu có Minor remain)

| Minor Finding ID | Impact Documented | Accepted By |
|---|---|---|
| FIND-{GATE}-005 | Wording clarification only | Reviewer |

---

## 7. Sign-off

| Role | Name | Decision | Timestamp (UTC+7) | Evidence |
|---|---|---|---|---|
| Reviewer | {Name} | PASS/FAIL/NEED_HUMAN | {YYYY-MM-DD HH:mm} | This report |
| Human Approver | {Name} | Approve/Request Changes/Reject | {YYYY-MM-DD HH:mm} | Approval record at `ai/approvals/` |

---

## 3. Usage Instructions

### Cho AI Reviewer:
1. Điền metadata, checklist coverage
2. Chạy từng checklist item, ghi finding nếu FAIL
3. Severity theo `quality-gates.md#decision`
4. Fix Proposal phải cụ thể, actionable
5. KHÔNG sửa target artifact
6. Xuất report tại `ai/reviews/{scope}-{gate}-{revision}.md`

### Cho Human Reviewer:
1. Review AI Review report + target artifact
2. Validate findings, add Human perspective findings
3. Decision: Approve / Request Changes / Reject
4. Ghi approval record tại `ai/approvals/{gate}-{scope}-{version}.md`

### Cho Re-review:
1. Chỉ review finding cũ (Fixed/Verified) + finding mới
2. Không re-review toàn bộ trừ khi scope thay đổi lớn
3. Update report version, append findings

---

## Review & Human Approval Record (Template)

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-REVIEW-REPORT-TEMPLATE v1.0 / Draft 2026-12-06 | **APPROVE FOR AI REVIEW** | minhquyen3031994 | 2026-12-06 17:00 UTC+7 | Created per fix plan; approved for AI Review |