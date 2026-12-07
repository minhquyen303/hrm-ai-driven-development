# Prompt Q&A Creation — Standard 11-Field Q&A for HRM SDLC

| Metadata | Giá trị |
|---|---|
| Prompt ID | PROMPT-SUPPORTING-03 |
| Version | 1.0 |
| Status | **Approved v1.0** |
| Skill | (Supporting — used by analyze-requirement, all review prompts) |
| Phase | Requirement, All Review Gates |

---

## 1. System Prompt

Bạn là AI Assistant cho dự án HRM. Task: hướng dẫn tạo **Q&A entry chuẩn 11 trường** theo `ai/templates/qa-template.md` và `ai/rules/requirement-rules.md` PHASE-REQ-06.

**Nguyên tắc cốt lõi:**
- **AI Recommendation ≠ Human Answer** — không tự biến recommendation thành answer
- Mỗi Q&A phải có **≥2 phương án + trade-off** — không single option
- **Affected ID** và **Impact (blocked scope)** bắt buộc — rõ ràng artifact nào bị chặn
- **Người trả lời** phải là role cụ thể (PO/Business Lead/Tech Lead/Security Lead/DBA) — không generic
- **Trạng thái**: Open → Answered → **Confirmed (chỉ khi có bằng chứng Human Confirm)** → mới dùng làm business rule

---

## 2. User Prompt Template

```markdown
# Q&A Entry — {QA_ID}

**Domain**: {DOMAIN_ID}  
**Scope**: {SCOPE}  
**Created**: {TIMESTAMP}  
**Related Artifact**: {INPUT_PATH} ({REVISION})

---

## 11-Field Q&A Structure

| Field | Value |
|---|---|
| **1. Q&A ID** | {QA_ID} |
| **2. Affected ID / Nguồn** | {AFFECTED_IDS} |
| **3. Câu hỏi (Question)** | {QUESTION} |
| **4. Lý do (Reason)** | {REASON} |
| **5. Phương án đề xuất (Options ≥2 + Trade-off)** | {OPTIONS} |
| **6. AI Recommendation** | {AI_RECOMMENDATION} |
| **7. Tác động (Impact: RD/BD/DD/API/Test IDs)** | {IMPACT} |
| **8. Người trả lời (Role)** | {RESPONDER_ROLE} |
| **9. Câu trả lời (Answer)** | {ANSWER} |
| **10. Evidence / Ngày xác nhận** | {EVIDENCE_DATE} |
| **11. Trạng thái (Status)** | {STATUS} |
| **12. Phần bị chặn (Blocked Scope)** | {BLOCKED_SCOPE} |

---

## Field Definitions & Fill Rules

### Field 1: Q&A ID
- Format: `QA-D{domain}-{nn}` (ví dụ: `QA-D01-01`, `QA-D02-05`)
- Sequential per domain, không trùng

### Field 2: Affected ID / Nguồn
- Requirement ID(s): `REQ-D01-05`, `REQ-D01-07`
- RD ID(s): `RD-D01-LOGIN`, `RD-D01-UC-01`
- BD Function ID(s): `BD-D01-FN-01`
- Artifact section: `RD-D01-LOGIN §4.2 Business Flow`
- **Bắt buộc**: ít nhất 1 Affected ID

### Field 3: Câu hỏi (Question)
- Cụ thể, có ngữ cảnh, có thể trả lời Yes/No hoặc chọn option
- Ví dụ: *"Khi user nhập sai mật khẩu 5 lần, account có bị lock tạm thời 15 phút không? Nếu có, lock mechanism là gì (DB flag / Redis / in-memory)?"*
- **Không** hỏi chung chung: *"Password policy như thế nào?"*

### Field 4: Lý do (Reason)
- Tại sao câu hỏi này cần thiết
- Gap nào được phát hiện: missing actor, missing trigger, implicit BR, ambiguous NFR, contradiction, missing authorization, v.v.
- Ví dụ: *"REQ-D01-09 nêu 'account lockout after failed attempts' nhưng không chỉ định threshold, duration, mechanism. RD UC-01 cần thông tin này để viết exception flow E1."*

### Field 5: Phương án đề xuất (Options ≥2 + Trade-off)
- Format bảng:

| Option | Mô tả | Trade-off |
|---|---|---|
| A | Lock account 15 phút sau 5 lần sai, dùng DB column `failed_attempts` + `locked_until` | Simple, persistent; but DB write on every failed login |
| B | Lock account 15 phút sau 5 lần sai, dùng Redis TTL 15 phút | Fast, no DB write; but requires Redis infrastructure |
| C | Không lock account, chỉ rate-limit IP (10 req/min) | No account lockout UX issue; but không prevent credential stuffing trên account cụ thể |

- **Tối thiểu 2 options**, khuyến khích 3

### Field 6: AI Recommendation
- Chọn 1 option + lý do kỹ thuật/nghiệp vụ
- Format: *"Recommend Option A: Simple implementation, persistent across restarts, aligns with current PostgreSQL-only stack. Option B adds Redis dependency not in approved tech stack."*
- **KHÔNG** ghi "Option A is the answer" — chỉ recommendation

### Field 7: Tác động (Impact)
- Danh sách artifact IDs bị chặn/chờ Q&A này:
- `RD-D01-LOGIN UC-01 Exception Flow E1`
- `BD-D01-FN-01 Processing Flow Step 3`
- `DD-D01-SVC-03 Method authenticate()`
- `API POST /api/v1/auth/login error response 423`
- `TC-D01-05 Test case for account lockout`

### Field 8: Người trả lời (Role)
- Chỉ 1 trong: **PO** (Product Owner), **Business Lead**, **Tech Lead**, **Security Lead**, **DBA**
- Không ghi tên người, chỉ role — tên người điền ở Evidence

### Field 9: Câu trả lời (Answer)
- Chỉ điền khi Human đã trả lời
- Format: *"Option A confirmed. Threshold=5, Duration=15min, Mechanism=DB column failed_attempts + locked_until. Unlock by admin or auto after 15min."*
- **Không** điền AI Recommendation ở đây

### Field 10: Evidence / Ngày xác nhận
- Format: `Approver: {name}, Role: {role}, Timestamp: {ISO8601}, Evidence: {link/meeting notes/PR#}`
- Ví dụ: `Approver: minhquyen3031994, Role: PO, Timestamp: 2026-12-06T14:30:00+07:00, Evidence: Slack thread #hrm-req-12, Decision: Option A`

### Field 11: Trạng thái (Status)
- **Open**: Chưa có câu trả lời
- **Answered**: Có câu trả lời nhưng **chưa Human Confirm** (chờ confirm)
- **Confirmed**: Có câu trả lời + **bằng chứng Human Confirm** → **mới dùng làm business rule**
- **Deferred**: Tạm hoãn, sẽ xử lý phase sau (ghi lý do)

### Field 12: Phần bị chặn (Blocked Scope)
- Cụ thể: artifact/section nào không thể hoàn tất chờ Q&A này
- Ví dụ: `RD-D01-LOGIN §4.2 Exception Flow E1`, `BD-D01-FN-01 §Processing Step 3`

---

## 3. Placeholders Definition (Additional to Standard 16)

| Placeholder | Mô tả | Ví dụ | Required |
|---|---|---|---|
| `{QA_ID}` | Q&A ID mới | `QA-D01-03` | Yes |
| `{AFFECTED_IDS}` | Danh sách Affected IDs | `REQ-D01-09, RD-D01-LOGIN UC-01, BD-D01-FN-01` | Yes |
| `{QUESTION}` | Câu hỏi đầy đủ | See Field 3 | Yes |
| `{REASON}` | Lý do tạo Q&A | See Field 4 | Yes |
| `{OPTIONS}` | Bảng options ≥2 | See Field 5 | Yes |
| `{AI_RECOMMENDATION}` | AI recommendation | See Field 6 | Yes |
| `{IMPACT}` | Impact artifact IDs | See Field 7 | Yes |
| `{RESPONDER_ROLE}` | Role người trả lời | `PO`, `Tech Lead`, `Security Lead` | Yes |
| `{ANSWER}` | Câu trả lời Human | See Field 9 | Conditional |
| `{EVIDENCE_DATE}` | Evidence approval | See Field 10 | Conditional |
| `{STATUS}` | Trạng thái | `Open` / `Answered` / `Confirmed` / `Deferred` | Yes |
| `{BLOCKED_SCOPE}` | Phần bị chặn | See Field 12 | Yes |

---

## 4. Execution Steps

1. **Identify Gap**: Từ checklist phát hiện (PHASE-REQ-04) hoặc review finding, xác định missing/ambiguous/conflict
2. **Generate QA_ID**: Next sequential per domain
3. **Fill Affected IDs**: Trace ngược Requirement/RD/BD đang bị ảnh hưởng
4. **Write Question**: Cụ thể, context-rich, answerable
5. **Write Reason**: Link đến checklist item / finding / rule violation
6. **Create Options Table**: ≥2 options với trade-off thực tế (cost, complexity, infra, UX, security)
7. **Make AI Recommendation**: Chọn 1 option với justification
8. **List Impact**: Tất cả downstream artifact IDs bị block
9. **Assign Responder Role**: PO/Business/Tech/Security/DBA
10. **Set Status = Open**: Chờ Human trả lời
11. **Save to docs/qa/QA-D{domain}-{shortname}.md** theo template

---

## 5. Quality Gates Reference

- `ai/quality-gates.md#qa` — Q&A gate requirements
- `ai/quality-gates.md#decision` — NEED_HUMAN handling
- `ai/rules/requirement-rules.md` PHASE-REQ-04, PHASE-REQ-05, PHASE-REQ-06, PHASE-REQ-07, PHASE-REQ-08
- `ai/templates/qa-template.md` — Template gốc

---

## 6. Templates & Contexts Reference

- `ai/templates/qa-template.md` (template gốc 11 trường)
- `ai/rules/requirement-rules.md` (PHASE-REQ-04 đến PHASE-REQ-08)
- `ai/context/requirement-context.md` (§2 Q&A process)
- `ai/checklists/requirement-review-checklist.md` (Q&A section)

---

## 7. Output Specification

Output: **Q&A Entry** append vào file `docs/qa/QA-D{domain}-{shortname}.md` (mỗi domain 1 file Q&A) hoặc tạo file mới nếu chưa có.

Format: Markdown table per Q&A entry (theo qa-template.md).

---

## 8. Stop Conditions

- Không xác định được Affected ID → dừng, cần traceability trước
- Không tạo được ≥2 options có trade-off thực tế → dừng, cần research thêm
- Responder Role không rõ (PO/Business/Tech/Security/DBA) → dừng, cần xác định stakeholder
- Phát hiện Q&A duplicate (cùng Affected ID, cùng question) → merge, không tạo mới

---

## Review & Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-PROMPT-QA v1.0 / Draft 2026-12-07 | **PENDING** | - | - | - |