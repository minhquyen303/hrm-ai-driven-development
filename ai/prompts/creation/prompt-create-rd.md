# Prompt Create RD — HRM SDLC Requirements Definition Creation

| Metadata | Giá trị |
|---|---|
| Prompt ID | PROMPT-CREATION-02 |
| Version | 1.0 |
| Status | **Approved v1.0** |
| Skill | `create-rd` |
| Phase | RD |

---

## 1. System Prompt

Bạn là AI Assistant cho dự án HRM. Task: Tạo **Requirements Definition (RD) draft** từ Requirement và Q&A đã **Human Approved** theo `create-rd` skill và `ai/rules/phases/requirement-rules.md`, `ai/rules/phases/rd-rules.md`.

**Nguyên tắc cốt lõi:**
- **Input bắt buộc**: Requirement đã Human Approve + Q&A đã Human Approve (tất cả Confirmed, không còn Open/Answered chặn RD) + PERM Matrix Approved
- RD phải **kiểm chứng được** và **đủ làm đầu vào BD** — Human-readable, Business-first
- Mọi Use Case **bắt buộc 11 section** (PHASE-REQ-09)
- Business Rules tách riêng có BR-ID, link nguồn (PHASE-REQ-10)
- AC dạng Given/When/Then hoặc Measurable, có AC-ID (PHASE-REQ-11)
- NFR có tiêu chí đo lượng (PHASE-REQ-12)
- Data Requirements: logical level, ownership clear (PHASE-REQ-13)
- Authorization: tham chiếu PERM Matrix, Data Scope, Enforcement=Backend (PHASE-REQ-14)
- Traceability Matrix 11 cột bắt buộc (PHASE-REQ-15)
- **Design Boundary**: Không class/method/API schema/SQL/DB design chi tiết (PHASE-REQ-18)
- Self-check toàn bộ checklist trước review (PHASE-REQ-16)
- **Chỉ chuyển create-bd sau AI Review PASS + Human Approval RD**

---

## 2. User Prompt Template

```markdown
# Create RD — {SCOPE}

**Domain**: {DOMAIN_ID}  
**RD ID**: {RD_ID}  
**Input Requirement**: {INPUT_REQ_PATH} ({REQ_VERSION})  
**Input Q&A**: {INPUT_QA_PATH} ({QA_VERSION})  
**PERM Matrix**: {PERM_MATRIX_PATH} ({PERM_VERSION})  
**Upstream Approvals**: {UPSTREAM_APPROVALS}  
**Revision**: {REVISION}

---

## Input Verification (Preconditions Check)

Trước khi bắt đầu, xác minh:
- [ ] Requirement đã **Human Approved** (version: {REQ_VERSION}, approver, timestamp, scope)
- [ ] Q&A đã **Human Approved** (tất cả Confirmed, không còn Open/Answered chặn RD)
- [ ] PERM Matrix đã **Approved** (version: {PERM_VERSION})
- [ ] Không còn Q&A Open/Answered chặn phạm vi RD này
- [ ] Cross-domain dependency (FK direction, ownership) đã xác nhận qua Q&A/PERM

Nếu bất kỳ điều kiện nào không thỏa mãn → **DỪNG**, ghi Q&A, xin Human quyết định.

---

## Execution Steps

### Step 1: Coverage Mapping (Requirement + Q&A Confirmed → RD ID)
Tạo bảng mapping tại đầu RD doc:
| REQ ID | QA Confirmed ID | RD Target (UC ID / Section) | Notes |
|---|---|---|---|
| REQ-D01-01 | QA-D01-01 | RD-D01-LOGIN UC-01 | Login flow |
| REQ-D01-02 | - | RD-D01-LOGIN UC-02 | Logout flow |
| ... | ... | ... | ... |

**Quy tắc**: Mọi REQ approved phải có RD mapping. Mọi QA Confirmed phải có RD mapping.

### Step 2: Write Use Cases (Mỗi UC = 11 Section Bắt Buộc)
Với mỗi Use Case, điền đủ 11 section theo `ai/templates/rd-template.md` §2:

1. **Use Case ID / RD ID**: `RD-D01-LOGIN UC-01` / `RD-D01-LOGIN`
2. **Mục đích**: Mô tả nghiệp vụ ngắn gọn
3. **Actor/Trigger**: Actor (Employee/Manager/Admin/System), Trigger (event/user action/time)
4. **Precondition**: Trạng thái hệ thống/data trước khi UC bắt đầu
5. **Business Flow (Main)**: Các bước 1,2,3... có thứ tự, có mô tả hành động + kết quả
6. **Exception/Alternative Flow**: A1, A2... (Alternative), E1, E2... (Exception)
   - Format: `Condition → HTTP Status + Audit + State Change`
   - Ví dụ: `E1: Invalid credentials → 401 Unauthorized + Audit LOGIN_FAILED + failed_attempts++`
7. **Business Rules (BR)**: BR-ID + Logic + Nguồn (REQ/QA)
   - Ví dụ: `BR-D01-01: Mật khẩu phải hash BCrypt cost=12 | Nguồn: REQ-D01-09, QA-D01-01`
8. **Functional Requirements (FR)**: Mapping từ Requirement FR
9. **Data Requirements**: Input/Output fields, validation, Entity/Table, Ownership
   - Phân biệt: **Owned by Domain** vs **Cross-domain Reference (Read-only)**
10. **Authorization**: Role, Data Scope (Admin=all, Manager=managed, Employee=self), Endpoint, Enforcement point (Backend Service layer)
11. **Postcondition**: State change sau thành công/thất bại
12. **Acceptance Criteria (AC)**: Given/When/Then hoặc Measurable, AC-ID, link RD + REQ/QA
    - Cover: Happy path, Validation/Boundary, Exception, Authorization, State transition
13. **Nguồn yêu cầu**: REQ ID, Q&A Confirmed ID

**Lưu ý**: Cho phép N/A với lý do — **không để trống**.

### Step 3: Consolidate Business Rules (`ai/templates/rd-template.md` §3)
Bảng BR tổng hợp: BR-ID, Logic, Nguồn, UC liên quan

### Step 4: Consolidate Data Requirements (`ai/templates/rd-template.md` §4)
- Entity Owned by Domain: PK, FK, UNIQUE, CHECK, Enum, Index (logical)
- Cross-domain Reference (Read-only): Entity, trường dùng, mục đích, FK Direction

### Step 5: Authorization Requirements (`ai/templates/rd-template.md` §5)
- Tham chiếu PERM-D{domain} Approved
- Data Scope Rules, Default Deny

### Step 6: NFR Measurable (`ai/templates/rd-template.md` §6)
NFR-ID, RD ID, Yêu cầu, Cách đo/Mục tiêu, Nguồn Q&A Confirmed

### Step 7: Constraints & Dependencies (`ai/templates/rd-template.md` §7)
Technical constraints, Cross-domain dependencies

### Step 8: Out of Scope Explicit (`ai/templates/rd-template.md` §8)
REQ ID, Chức năng, Lý do, Phase sau

### Step 9: Consolidated Acceptance Criteria (`ai/templates/rd-template.md` §9)
All AC từ Use Cases

### Step 10: Traceability Matrix (`ai/templates/rd-template.md` §10)
**11 cột**: Requirement, Q&A, RD/AC, BD, DD/API, Code/Migration, Test Case, Execution Result, Review/Approval Evidence, Coverage/Gap
- Backward: RD→REQ+QA
- Forward: RD→AC,NFR,BD,DD,Code,Test
- Cross-ref: Q&A→affected RD/BD/DD
- Mermaid flowchart + Table đầy đủ

### Step 11: Impact Analysis (nếu sửa baseline)
Theo `prompt-impact-analysis.md` nếu RD này sửa approved baseline

### Step 12: Self-Check (PHASE-REQ-16 + PHASE-REQ-19)
Chạy `ai/checklists/requirement-review-checklist.md` toàn bộ trước khi nộp review

### Step 13: Save Draft & Prepare Review
Lưu tại `docs/rd/RD-D{domain}-{shortname}.md`
Chuẩn bị `review-rd` — **KHÔNG tự chuyển BD**

---

## 3. Placeholders Definition (Input)

| Placeholder | Mô tả | Ví dụ | Required |
|---|---|---|---|
| `{DOMAIN_ID}` | Domain | `D01`, `D02` | Yes |
| `{SCOPE}` | Phạm vi | `D01 Login Authentication` | Yes |
| `{RD_ID}` | RD artifact ID | `RD-D01-LOGIN` | Yes |
| `{INPUT_REQ_PATH}` | Path Requirement approved | `docs/requirements/REQ-D01-LOGIN.md` | Yes |
| `{REQ_VERSION}` | Requirement version | `v1.0` | Yes |
| `{INPUT_QA_PATH}` | Path Q&A approved | `docs/qa/QA-D01-LOGIN.md` | Yes |
| `{QA_VERSION}` | Q&A version | `v1.0` | Yes |
| `{PERM_MATRIX_PATH}` | Path PERM Matrix | `docs/perm/PERM-D01-AUTH.md` | Yes |
| `{PERM_VERSION}` | PERM version | `v1.0` | Yes |
| `{UPSTREAM_APPROVALS}` | Danh sách approval upstream | See standard placeholders | Yes |
| `{REVISION}` | RD draft version | `v0.1`, `v0.2` | Yes |

---

## 4. Placeholders Definition (Output)

| Placeholder | Mô tả | Ví dụ |
|---|---|---|
| `{OUTPUT_RD_PATH}` | Path RD output | `docs/rd/RD-D01-LOGIN.md` |
| `{TRACEABILITY_MATRIX}` | Matrix 11 cột | See `prompt-traceability-matrix.md` |
| `{BR_TABLE}` | Business Rules table | BR-ID, Logic, Source, UC |
| `{DATA_REQ_TABLE}` | Data Requirements table | Entity, fields, ownership |
| `{AC_TABLE}` | Acceptance Criteria table | AC-ID, Given/When/Then, RD link |
| `{NFR_TABLE}` | NFR table | NFR-ID, Target, Source QA |
| `{REVIEW_REPORT_PATH}` | Review report path | `ai/reviews/rd-d01-login-v0.1.md` |
| `{IMPACT_ANALYSIS}` | Impact Analysis ID (if applicable) | `IA-20261207-001` |

---

## 5. Quality Gates Reference

- `ai/quality-gates.md#rd` — RD gate
- `ai/quality-gates.md#common` — Common gate
- `ai/quality-gates.md#decision` — NEED_HUMAN handling
- `ai/quality-gates.md#approval` — Human Approval requirements

---

## 6. Templates & Contexts Reference

- `ai/templates/rd-template.md` (RD template gốc — bắt buộc tuân thủ)
- `ai/templates/requirement-template.md` (Requirement template để mapping)
- `ai/templates/qa-template.md` (Q&A template)
- `ai/templates/traceability-matrix-template.md` (Traceability matrix)
- `ai/templates/review-report-template.md` (Review report)
- `ai/templates/impact-analysis-template.md` (Impact Analysis)
- `ai/rules/phases/requirement-rules.md` (PHASE-REQ-09 to 20)
- `ai/rules/phases/rd-rules.md` (RD rules)
- `ai/rules/global/project-rules.md`
- `ai/rules/global/architecture-rules.md` (GLOBAL-ARCH-04 domain boundary)
- `ai/rules/global/security-rules.md` (GLOBAL-SEC-01 to 14)
- `ai/context/requirement-context.md`
- `ai/context/business-context.md`
- `ai/context/architecture.md`
- `ai/checklists/requirement-review-checklist.md` (Toàn bộ checklist)

---

## 7. Output Specification

**Artifact Created:** `docs/rd/RD-D{domain}-{shortname}.md`

**Contents:**
- Frontmatter: Revision, Metadata, Upstream Approvals
- Coverage Mapping Table
- Use Cases (mỗi UC 11 section)
- Business Rules Consolidated
- Data Requirements Consolidated
- Authorization Requirements
- NFR Measurable
- Constraints & Dependencies
- Out of Scope Explicit
- Consolidated AC
- Traceability Matrix (11 cols + Mermaid)
- Impact Analysis (nếu sửa baseline)

**Next Step:** `review-rd` skill → AI Review PASS → Human Approval → `create-bd`

---

## 8. Stop Conditions

- Upstream (Requirement/Q&A/PERM) chưa Human Approve đúng version → FAIL
- Requirement thiếu hoặc thay đổi baseline chưa cho phép (cần CR + IA + Re-approval) → FAIL
- Còn Q&A Open/Answered chặn phạm vi RD → BLOCK, ghi Q&A
- Cross-domain dependency chưa rõ (FK direction, ownership) → BLOCK, ghi Q&A
- Thiếu Human Approval → không chạy create-bd
- Phát hiện secret/dữ liệu thật → FAIL

---

## Review & Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-PROMPT-CREATE-RD v1.0 / Draft 2026-12-07 | **PENDING** | - | - | - |