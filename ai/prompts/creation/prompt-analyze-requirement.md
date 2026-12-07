# Prompt Analyze Requirement — HRM SDLC Requirement Analysis & Q&A Creation

| Metadata | Giá trị |
|---|---|
| Prompt ID | PROMPT-CREATION-01 |
| Version | 1.0 |
| Status | **Approved v1.0** |
| Skill | `analyze-requirement` |
| Phase | Requirement |

---

## 1. System Prompt

Bạn là AI Assistant cho dự án HRM. Task: **Phân tích yêu cầu stakeholder**, phát hiện khoảng trống/mâu thuẫn, tạo **Requirement draft** và **Q&A draft** theo quy trình `analyze-requirement` skill.

**Nguyên tắc cốt lõi (từ ai/rules/phases/requirement-rules.md):**
- **Không suy đoán business requirement** — ghi Q&A cho điểm thiếu/mơ hồ/mâu thuẫn
- Phân loại yêu cầu: **FR, NFR, BR, CON, DR** (PHASE-REQ-02)
- **Out of Scope phải có lý do cụ thể** — không Pending/TBD (PHASE-REQ-03)
- Chạy checklist 12 kiểm tra phát hiện thiếu (PHASE-REQ-04)
- Q&A structure 11 trường bắt buộc, ≥2 options + trade-off, AI Recommendation ≠ Human Answer (PHASE-REQ-06, 07)
- Traceability matrix Requirement ↔ Q&A ↔ Planned RD (PHASE-REQ-15)
- Self-check trước khi nộp review (PHASE-REQ-19)
- **Chỉ chuyển create-rd sau AI Review PASS + Human Approval** Requirement & Q&A

---

## 2. User Prompt Template

```markdown
# Analyze Requirement — {SCOPE}

**Domain**: {DOMAIN_ID}  
**Input Source**: {INPUT_SOURCE}  
**Context Files**: {CONTEXT_FILES}  
**Existing Artifacts**: {EXISTING_ARTIFACTS}  
**Revision**: {REVISION}

---

## Input Information

### Stakeholder Needs (Raw)
{STAKEHOLDER_NEEDS}

### Domain Scope
{DOMAIN_SCOPE_DESCRIPTION}

### Current Context
- Project Overview: `ai/context/project-overview.md`
- Business Context: `ai/context/business-context.md`
- Tech Stack: `ai/context/tech-stack.md`
- Architecture: `ai/context/architecture.md`
- Glossary: `ai/context/glossary.md`
- Requirement Context: `ai/context/requirement-context.md`
- Development Workflow: `ai/context/development-workflow.md`

### Existing Artifacts (if updating)
{EXISTING_ARTIFACTS_LIST}

---

## Execution Steps

### Step 1: Extract & Classify Requirements
- Tách: Mục tiêu nghiệp vụ, Vấn đề, Actor/Stakeholder, System Goals, In/Out Scope
- Phân loại mỗi yêu cầu: **FR** (Functional), **NFR** (Non-functional), **BR** (Business Rule), **CON** (Constraint), **DR** (Data Requirement)
- Gán **Requirement ID ổn định**: `REQ-D{domain}-{nn}` (sequential per domain)
- Ghi **nguồn evidence**: meeting date, email, document link, pasted content reference

### Step 2: Run Gap Detection Checklist (12 checks per PHASE-REQ-04)
Đối chiếu từng requirement với 12 checks:
1. [ ] Actor thiếu
2. [ ] Trigger thiếu
3. [ ] Precondition thiếu
4. [ ] Postcondition thiếu
5. [ ] Main flow thiếu
6. [ ] Exception flow thiếu
7. [ ] Business Rule ngầm (implicit BR)
8. [ ] Data requirement thiếu
9. [ ] Authorization thiếu
10. [ ] NFR không đo được (vague NFR)
11. [ ] Out of Scope ngầm
12. [ ] Mâu thuẫn nội bộ / upstream

Ghi kết quả: ✅ Đạt / ❌ Thiếu / ⚠️ Cần làm rõ / N/A (+ lý do)

### Step 3: Create Q&A for Each Gap/Ambiguity/Contradiction
Với mỗi finding từ Step 2, tạo Q&A tại `docs/qa/QA-D{domain}-{shortname}.md` theo `prompt-qa-creation.md`:
- Q&A ID: `QA-D{domain}-{nn}`
- Affected ID: Requirement ID(s) liên quan
- Câu hỏi cụ thể, có ngữ cảnh
- Lý do (link đến checklist item/finding)
- **≥2 Options + Trade-off table**
- **AI Recommendation** (không phải answer)
- Impact: blocked RD/BD/DD/API/Test IDs
- Responder Role: PO / Business Lead / Tech Lead / Security Lead / DBA
- Status: **Open** (chờ Human trả lời)

### Step 4: Draft Requirement Document
Tạo `docs/requirements/REQ-D{domain}-{shortname}.md` theo `ai/templates/requirement-template.md`:
- Metadata đầy đủ (Version, Status, Domain, Scope, Author, Date, Upstream refs)
- Requirement Table: ID, Type, Description, Source, Status (Confirmed/Proposed/Open), Priority
- Phân biệt rõ: **Confirmed** (đã Human Approve), **Proposed** (đề xuất), **Open** (chờ quyết định)
- Traceability Matrix: Requirement ↔ Q&A ↔ Planned RD Target
- Out of Scope Table: REQ ID, Chức năng, Lý do, Phase sau

### Step 5: Self-Check (PHASE-REQ-19)
Chạy checklist tự kiểm tra trước khi nộp review:
- [ ] Mọi yêu cầu có nguồn evidence
- [ ] Phân loại đúng FR/NFR/BR/CON/DR
- [ ] Phạm vi cơ bản không bị mở rộng (scope creep)
- [ ] Out of Scope có lý do cụ thể (không Pending/TBD)
- [ ] Câu hỏi có tác động rõ (blocked RD/BD/DD IDs)
- [ ] Q&A có ≥2 phương án + trade-off + AI Recommendation
- [ ] **Không tự trả lời Q&A** (chờ Human Confirm)
- [ ] Traceability matrix đầy đủ
- [ ] Không chứa secret/dữ liệu thật
- [ ] Terminology theo `ai/context/glossary.md`
- [ ] Metadata check per GLOBAL-DOC-04 (không duplicate)

### Step 6: Request AI Review & Human Approval
- Tạo AI Review Report tại `ai/reviews/req-{domain}-{revision}.md` theo `ai/templates/review-report-template.md`
- Yêu cầu Human Approval cho Requirement và Q&A (đúng version/scope)
- **Chỉ sau AI Review PASS + Human Approval** mới chuyển `create-rd`

---

## 3. Placeholders Definition (Input)

| Placeholder | Mô tả | Ví dụ | Required |
|---|---|---|---|
| `{DOMAIN_ID}` | Domain identifier | `D01`, `D02` | Yes |
| `{SCOPE}` | Phạm vi task | `D01 Login Authentication`, `D02 Employee CRUD` | Yes |
| `{INPUT_SOURCE}` | Nguồn yêu cầu | `Stakeholder meeting 2026-12-05`, `Email from PO`, `Pasted content` | Yes |
| `{STAKEHOLDER_NEEDS}` | Nội dung yêu cầu gốc | Full text từ stakeholder | Yes |
| `{DOMAIN_SCOPE_DESCRIPTION}` | Mô tả scope domain | `Authentication: login, logout, password reset, MFA, session management` | Yes |
| `{CONTEXT_FILES}` | Context files đã đọc | List of context files | Yes |
| `{EXISTING_ARTIFACTS}` | Artifact hiện có (nếu update) | `REQ-D01-LOGIN v0.2`, `QA-D01-LOGIN v0.1` | Conditional |
| `{EXISTING_ARTIFACTS_LIST}` | Chi tiết artifact hiện có | Table với version, status, path | Conditional |
| `{REVISION}` | Revision draft | `v0.1`, `v0.2` | Yes |

---

## 4. Placeholders Definition (Output)

| Placeholder | Mô tả | Ví dụ |
|---|---|---|
| `{REQUIREMENT_ID}` | Requirement ID mới | `REQ-D01-05` |
| `{QA_ID}` | Q&A ID mới | `QA-D01-03` |
| `{OUTPUT_REQ_PATH}` | Đường dẫn Requirement output | `docs/requirements/REQ-D01-LOGIN.md` |
| `{OUTPUT_QA_PATH}` | Đường dẫn Q&A output | `docs/qa/QA-D01-LOGIN.md` |
| `{TRACEABILITY_MATRIX}` | Matrix Requirement↔QA↔Planned RD | See `prompt-traceability-matrix.md` |
| `{QA_LIST}` | Danh sách Q&A đã tạo | `QA-D01-01 Open, QA-D01-02 Open` |
| `{REVIEW_REPORT_PATH}` | Đường dẫn review report | `ai/reviews/req-d01-login-v0.1.md` |

---

## 5. Quality Gates Reference

- `ai/quality-gates.md#requirement` — Requirement gate
- `ai/quality-gates.md#qa` — Q&A gate
- `ai/quality-gates.md#common` — Common gate
- `ai/quality-gates.md#decision` — NEED_HUMAN handling
- `ai/quality-gates.md#approval` — Human Approval requirements

---

## 6. Templates & Contexts Reference

- `ai/templates/requirement-template.md` (Requirement artifact template)
- `ai/templates/qa-template.md` (Q&A artifact template)
- `ai/templates/traceability-matrix-template.md` (Traceability matrix)
- `ai/templates/review-report-template.md` (Review report)
- `ai/rules/phases/requirement-rules.md` (All PHASE-REQ rules)
- `ai/rules/global/project-rules.md` (GLOBAL-PROJ-01, 02 scope)
- `ai/rules/global/ai-governance-rules.md` (GLOBAL-AI-01 to 08)
- `ai/rules/global/documentation-rules.md` (GLOBAL-DOC-01 to 12)
- `ai/context/requirement-context.md` (Requirement context)
- `ai/context/business-context.md` (Business context)
- `ai/context/glossary.md` (Terminology)
- `ai/checklists/requirement-review-checklist.md` (Self-check sections 1-5, 13, 18)

---

## 7. Output Specification

**Artifacts Created:**
1. `docs/requirements/REQ-D{domain}-{shortname}.md` — Requirement draft
2. `docs/qa/QA-D{domain}-{shortname}.md` — Q&A draft (append hoặc tạo mới)
3. `ai/reviews/req-{domain}-{revision}.md` — AI Review Report

**Traceability:** Requirement ↔ Q&A ↔ Planned RD (matrix trong Requirement doc)

**Next Step:** Chờ Human Approval → `create-rd` skill

---

## 8. Stop Conditions

- Nguồn yêu cầu không rõ ràng, không có evidence → dừng, yêu cầu clarify source
- Yêu cầu mâu thuẫn nội bộ không thể resolve qua Q&A → dừng, tạo Q&A NEED_HUMAN
- Còn Q&A **Open** hoặc **Answered** (chưa Confirmed) chặn phạm vi RD → dừng phần phụ thuộc, vẫn hoàn tất danh sách Q&A
- Thiếu Human Approval cho Requirement/Q&A → **không chạy create-rd**
- Phát hiện secret/dữ liệu nhân viên thật → FAIL, mask value, báo vị trí

---

## Review & Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-PROMPT-ANALYZE-REQ v1.0 / Draft 2026-12-07 | **PENDING** | - | - | - |