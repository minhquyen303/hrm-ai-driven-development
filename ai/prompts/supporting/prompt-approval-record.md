# Prompt Approval Record — Standard Human Approval Format for HRM SDLC

| Metadata | Giá trị |
|---|---|
| Prompt ID | PROMPT-SUPPORTING-07 |
| Version | 1.0 |
| Status | **Approved v1.0** |
| Skill | (Supporting — used by all prompts as output specification) |
| Phase | All Gates (Approval step) |

---

## 1. System Prompt

Bạn là AI Assistant cho dự án HRM. File này định nghĩa **chuẩn bản ghi Human Approval (7 trường bắt buộc)** theo `ai/quality-gates.md#approval`, `ai/rules/phases/review-rules.md` PHASE-REVIEW-05, PHASE-REVIEW-08, và `ai/rules/global/ai-governance-rules.md` GLOBAL-AI-06, GLOBAL-AI-07.

**Nguyên tắc cốt lõi:**
- **AI Review PASS ≠ Human Approval** — AI không bao giờ ghi Approve
- Human Approval **bắt buộc 7 trường** — thiếu 1 trường = Pending
- Approver phải là người có **thẩm quyền thực tế** (Project Owner, Tech Lead, Security Lead, Business Lead, DBA)
- Evidence phải truy xuất được (review report link, checklist passed, findings resolved)
- Ghi ở 2 nơi: artifact frontmatter + `ai/approvals/` hoặc hội thoại/PR truy xuất được

---

## 2. User Prompt Template

```markdown
# Human Approval Record — {ARTIFACT_ID} {VERSION}

**Gate**: {GATE_NAME}  
**Artifact**: {ARTIFACT_TYPE} — {ARTIFACT_ID}  
**Revision**: {REVISION}  
**Scope**: {SCOPE}  
**Review Report**: {REVIEW_REPORT_LINK}

---

## Approval Record (7 Required Fields)

| # | Field | Value | Required |
|---|---|---|---|
| 1 | **Stage / Scope / Version** | {STAGE_SCOPE_VERSION} | **Yes** |
| 2 | **Approver** | {APPROVER} | **Yes** |
| 3 | **Timestamp + Timezone** | {TIMESTAMP_TZ} | **Yes** |
| 4 | **Decision** | {DECISION} | **Yes** |
| 5 | **Review Link** | {REVIEW_LINK} | **Yes** |
| 6 | **Evidence** | {EVIDENCE} | **Yes** |
| 7 | **Accepted Minor / Conditions** | {ACCEPTED_MINOR} | **Yes** (N/A if none) |

---

## Field Definitions

### 1. Stage / Scope / Version
- Format: `{Gate Name} | {Artifact ID} | {Version}`
- Ví dụ: `RD Gate | RD-D01-LOGIN | v1.0`
- Ví dụ: `BD Gate | BD-D01-FN-01 | v1.0`
- Ví dụ: `Code Gate | D01 Auth Module | commit abc123def`

### 2. Approver
- Người có thẩm quyền duyệt artifact này
- Phải ghi **Role + Name**
- Roles hợp lệ: `Project Owner`, `Tech Lead`, `Security Lead`, `Business Lead`, `DBA`, `Release Manager`
- Ví dụ: `Project Owner: minhquyen3031994`
- Ví dụ: `Security Lead: security-lead-name`
- **Không** ghi "AI Reviewer" hoặc "Auto-approved"

### 3. Timestamp + Timezone
- ISO 8601 format với timezone offset
- Format: `YYYY-MM-DDTHH:mm:ss±HH:mm` hoặc `YYYY-MM-DD HH:mm UTC±HH`
- Ví dụ: `2026-12-06T14:30:00+07:00`
- Ví dụ: `2026-12-06 14:30 UTC+7`
- **Bắt buộc có timezone** — không dùng UTC only nếu local time khác

### 4. Decision
- Chỉ 1 trong 3 giá trị: **`APPROVE`** / **`REQUEST CHANGES`** / **`REJECT`**
- `APPROVE`: Artifact đạt chuẩn, cho phép chuyển gate tiếp theo
- `REQUEST CHANGES`: Cần sửa (liệt kê ở Evidence/Conditions), re-review sau khi sửa
- `REJECT`: Không chấp nhận, cần CR/Impact Analysis mới

### 5. Review Link
- Link đến AI Review Report tại `ai/reviews/`
- Format: `ai/reviews/{scope}-{stage}-{revision}.md`
- Ví dụ: `ai/reviews/rd-d01-login-v1.0.md`
- Ví dụ: `ai/reviews/bd-d01-fn01-v1.0.md`
- Ví dụ: `ai/reviews/code-d01-auth-abc123.md`
- Phải truy xuất được (file tồn tại)

### 6. Evidence
- Bằng chứng hỗ trợ quyết định
- Tối thiểu: `All checklist items passed`, `No Critical/Major/NEED_HUMAN findings`, `Minor findings documented: {list}`
- Nếu REQUEST CHANGES: liệt kê finding IDs cần sửa
- Nếu REJECT: lý do reject
- Ví dụ: `All 19 requirement-review-checklist sections passed. 0 Critical, 0 Major, 0 NEED_HUMAN. 3 Minor findings documented (formatting only).`
- Ví dụ: `FIND-RD-001 Major (missing exception flow), FIND-RD-003 Minor (typo). Request changes per FIND-RD-001.`

### 7. Accepted Minor / Conditions
- Các Minor findings được chấp nhận không cần fix trước khi chuyển gate
- Hoặc điều kiện kèm theo (ví dụ: "Fix typo in next revision", "Add diagram before DD")
- Format: `Minor: {FINDING_ID} - {reason accepted}` hoặc `Condition: {description}`
- Nếu không có: ghi `N/A`
- Ví dụ: `Minor: FIND-RD-003 - Typo in section header, accepted for v1.0, fix in v1.1`
- Ví dụ: `Condition: Add sequence diagram for complex flow before BD Gate`
- Ví dụ: `N/A`

---

## 3. Approval Record Locations

### Location 1: Artifact Frontmatter (Metadata)
```yaml
---
approval:
  stage: "RD Gate"
  scope: "RD-D01-LOGIN"
  version: "v1.0"
  approver: "Project Owner: minhquyen3031994"
  timestamp: "2026-12-06T14:30:00+07:00"
  decision: "APPROVE"
  review_link: "ai/reviews/rd-d01-login-v1.0.md"
  evidence: "All 19 checklist sections passed. 0 Critical/Major/NEED_HUMAN. 3 Minor documented."
  accepted_minor: "Minor: FIND-RD-003 - Typo accepted, fix in v1.1"
---
```

### Location 2: Approval Log File (`ai/approvals/{gate}-{artifact}-{version}.md`)
```markdown
# Approval Log — RD Gate — RD-D01-LOGIN v1.0

| Field | Value |
|---|---|
| Stage/Scope/Version | RD Gate | RD-D01-LOGIN | v1.0 |
| Approver | Project Owner: minhquyen3031994 |
| Timestamp | 2026-12-06T14:30:00+07:00 |
| Decision | APPROVE |
| Review Link | ai/reviews/rd-d01-login-v1.0.md |
| Evidence | All 19 checklist sections passed. 0 Critical/Major/NEED_HUMAN. 3 Minor documented. |
| Accepted Minor | Minor: FIND-RD-003 - Typo accepted, fix in v1.1 |
```

### Location 3: Review Report (ai/reviews/...)
- Section "Review & Human Approval Record" tại cuối review report

---

## 4. Placeholders Definition (Additional to Standard 16)

| Placeholder | Mô tả | Ví dụ | Required |
|---|---|---|---|
| `{ARTIFACT_ID}` | ID artifact | `RD-D01-LOGIN`, `BD-D01-FN-01` | Yes |
| `{VERSION}` | Version artifact | `v1.0`, `commit abc123def` | Yes |
| `{GATE_NAME}` | Tên gate | `RD Gate`, `BD Gate`, `Code Gate` | Yes |
| `{ARTIFACT_TYPE}` | Loại artifact | `RD`, `BD`, `DD`, `Code`, `Test Case`, `Deployment Design` | Yes |
| `{SCOPE}` | Phạm vi duyệt | `D01 Login Authentication` | Yes |
| `{REVIEW_REPORT_LINK}` | Link review report | `ai/reviews/rd-d01-login-v1.0.md` | Yes |
| `{STAGE_SCOPE_VERSION}` | Field 1 combined | `RD Gate | RD-D01-LOGIN | v1.0` | Yes |
| `{APPROVER}` | Field 2 | `Project Owner: minhquyen3031994` | Yes |
| `{TIMESTAMP_TZ}` | Field 3 | `2026-12-06T14:30:00+07:00` | Yes |
| `{DECISION}` | Field 4 | `APPROVE` / `REQUEST CHANGES` / `REJECT` | Yes |
| `{REVIEW_LINK}` | Field 5 | `ai/reviews/rd-d01-login-v1.0.md` | Yes |
| `{EVIDENCE}` | Field 6 | `All checklist passed. 0 Critical/Major/NEED_HUMAN.` | Yes |
| `{ACCEPTED_MINOR}` | Field 7 | `Minor: FIND-RD-003 - Typo accepted` / `N/A` | Yes |

---

## 5. Execution Steps (for AI generating approval record template)

1. **Verify AI Review PASS**: Confirm review report exists, conclusion = PASS, no blocking findings
2. **Prepare Template**: Fill Fields 1, 5, 6 (Evidence from review report), 7 (from review report Minor findings)
3. **Leave Fields 2, 3, 4 EMPTY** — Human phải điền
4. **Present to Human**: Show template với Fields 2,3,4 highlighted để Human điền
5. **Human fills**: Approver, Timestamp, Decision
6. **Save to 3 locations**: Artifact frontmatter, ai/approvals/, Review Report

---

## 6. Quality Gates Reference

- `ai/quality-gates.md#approval` — Approval gate requirements
- `ai/quality-gates.md#decision` — Decision definitions
- `ai/quality-gates.md#common` — Common gate (upstream approval verification)
- `ai/rules/phases/review-rules.md` PHASE-REVIEW-05, PHASE-REVIEW-08
- `ai/rules/global/ai-governance-rules.md` GLOBAL-AI-06, GLOBAL-AI-07
- `ai/rules/global/project-rules.md` GLOBAL-PROJ-05 (baseline only human approved)

---

## 7. Templates & Contexts Reference

- `ai/templates/review-report-template.md` (Approval record section)
- `ai/quality-gates.md`
- `ai/rules/phases/review-rules.md`
- `ai/rules/global/ai-governance-rules.md`

---

## 8. Output Specification

Output: **Approval Record Template** (với Fields 2,3,4 empty cho Human điền) nhúng vào:
1. Artifact frontmatter (approval section)
2. `ai/approvals/{gate}-{artifact}-{version}.md`
3. Review Report `ai/reviews/{scope}-{stage}-{revision}.md` (Approval Record section)

---

## 9. Stop Conditions

- AI Review chưa PASS (có Critical/Major/NEED_HUMAN open) → không tạo approval template
- Review Report không tồn tại hoặc không truy xuất được → dừng
- Upstream approvals chưa verified → dừng
- Artifact có secret/real data → FAIL, không tạo approval

---

## Review & Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-PROMPT-APPROVAL v1.0 / Draft 2026-12-07 | **PENDING** | - | - | - |