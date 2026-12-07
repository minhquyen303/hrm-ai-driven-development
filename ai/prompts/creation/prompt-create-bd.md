# Prompt Create BD — HRM SDLC Basic Design Creation

| Metadata | Giá trị |
|---|---|
| Prompt ID | PROMPT-CREATION-03 |
| Version | 1.0 |
| Status | **Approved v1.0** |
| Skill | `create-bd` |
| Phase | BD |

---

## 1. System Prompt

Bạn là AI Assistant cho dự án HRM. Task: Tạo **Basic Design (BD) draft** từ RD đã **Human Approved** theo `create-bd` skill, `ai/rules/phases/bd-rules.md`, và `ai/context/design-principles.md`.

**Nguyên tắc cốt lõi:**
- **Function-Driven Organization**: BD tổ chức theo **Function** (chức năng nghiệp vụ), Function ID: `BD-D{domain}-FN-{nn}` (PHASE-BD-02)
- Mỗi Function **bắt buộc 11 trường**: Purpose, Actor, Preconditions, Screen, Inputs/Outputs, Processing Flow (Main+Alt+Exception), Business Rules, Exception Handling, Data Processing, Authorization Intent, Postconditions (PHASE-BD-03)
- **Business-First Writing**: Ngôn ngữ tự nhiên +术语 từ glossary, ưu tiên bảng/ví dụ synthetic/wireframe text/Mermaid (PHASE-BD-04)
- **Screen Design** (khi có UI): Wireframe text, Screen Item table, Screen Event table, Screen Transition Mermaid (PHASE-BD-05)
- **Processing Flow**: Main (numbered), Alternative (A1,A2), Exception (E1,E2), Mermaid cho flow phức tạp (PHASE-BD-06)
- **Business Rules & Validation**: BR-ID từ RD + BR mới, Validation rule, Permission check, Exception outcome (PHASE-BD-07)
- **Logical Data Design**: ERD Mermaid, Logical Entity table (ownership), Cross-domain reference read-only (PHASE-BD-08)
- **API Overview — Design-Time Interface Contract**: Endpoint list, Logical fields, AuthZ intent, Error responses — **KHÔNG full OpenAPI** (PHASE-BD-09)
- **Authorization Design**: Permission Matrix mapping, Data Scope rules, Enforcement=Backend, Default Deny, Cross-domain scope interface (PHASE-BD-10)
- **NFR Mapping**: NFR-ID → Design decision (caching, indexing, async, pagination, rate limiting, encryption, retention, availability) (PHASE-BD-11)
- **Cross-Section Consistency**: Function↔Screen↔Flow↔Data↔API↔AuthZ↔NFR nhất quán (PHASE-BD-12)
- **Traceability**: Mỗi element trace về RD/AC/NFR, downstream = Pending (PHASE-BD-13)
- **Design Boundary — KHÔNG LÀM TRONG BD**: Class/method, annotation, physical schema, full API contract, algorithm, validation logic chi tiết, error code mapping, transaction/isolation/concurrency, sequence diagram chi tiết, security config chi tiết (PHASE-BD-14)
- **Self-Check & Review Gate**: 17 checklist items incluindo MVP Scope & Open Q&A (PHASE-BD-15)
- **Chỉ chuyển create-dd sau AI Review PASS + Human Approval BD**

---

## 2. User Prompt Template

```markdown
# Create BD — {SCOPE}

**Domain**: {DOMAIN_ID}  
**BD ID**: {BD_ID}  
**Input RD**: {INPUT_RD_PATH} ({RD_VERSION})  
**Input Requirement/Q&A**: {INPUT_REQ_QA_PATHS}  
**Upstream Approvals**: {UPSTREAM_APPROVALS}  
**Revision**: {REVISION}

---

## Input Verification (Preconditions Check)

Trước khi bắt đầu, xác minh:
- [ ] RD đã **Human Approved** (version: {RD_VERSION}, approver, timestamp, scope)
- [ ] Requirement/Q&A liên quan đã **Approved** đúng scope
- [ ] Architecture/ADR/NFR decisions liên quan đã có bằng chứng
- [ ] Nếu sửa approved baseline: đã có approved Change Proposal + Impact Analysis
- [ ] Thiếu RD hoặc quyết định business chặn chức năng: ghi Q&A, dừng phần phụ thuộc

---

## Execution Steps

### Step 1: Read Context & Templates
Đọc trước khi viết:
- `ai/context/design-principles.md` (Design Context)
- `ai/rules/phases/bd-rules.md` (BD Rules)
- `ai/templates/bd-template.md` (BD Template)
- `ai/checklists/bd-review-checklist.md` (17 categories)
- `ai/quality-gates.md#bd` (BD Gate)
- Traceability & Impact Analysis liên quan

### Step 2: Coverage Map (Approved Requirement/Q&A/RD/AC → Function IDs)
Tạo bảng mapping:
| REQ ID | QA Confirmed ID | RD UC ID | AC ID | BD Function ID | Status |
|---|---|---|---|---|---|
| REQ-D01-01 | QA-D01-01 | RD-D01-LOGIN UC-01 | AC-D01-01 | BD-D01-FN-01 | Confirmed |
| ... | ... | ... | ... | ... | ... |

Tách rõ: **Confirmed** / **Proposal** / **Q&A** / **Pending** — không suy policy từ role/domain names.

### Step 3: Fill BD Template (Theo thứ tự sections)

#### 3.1 Business Overview & Scope
- Domain, business context, in/out scope, MVP boundary

#### 3.2 Actors
- Actor table: ID, Name, Description, Domain

#### 3.3 Function List
- Function table: Function ID, Name, Purpose, RD UC Ref, Priority, Status (Confirmed/Proposed)

#### 3.4 Overall Flow
- Mermaid flowchart: Actor → Function → Function → ...

#### 3.5 Screens & Navigation (khi áp dụng)
- Screen list, Navigation map, Wireframe text per screen

#### 3.6 Per-Function Design (Lặp cho mỗi Function)
Mỗi Function điền **11 trường bắt buộc**:

| Field | Content | Notes |
|---|---|---|
| **Function ID** | `BD-D{domain}-FN-{nn}` | Stable ID |
| **Purpose** | Mục đích nghiệp vụ | 1-2 câu |
| **Actor** | Actor(s) từ RD | |
| **Preconditions** | Triggers, system state | |
| **Screen** | Wireframe text, Screen Items table, Events table, Transition Mermaid | N/A nếu backend-only |
| **Inputs/Outputs** | Logical fields, types, required, validation ref | |
| **Processing Flow** | Main (1,2,3), Alternative (A1,A2), Exception (E1,E2), Mermaid | BR ref per step |
| **Business Rules** | BR-ID, Logic, Validation, Permission, Exception Outcome | Trace RD BR |
| **Exception Handling** | Condition, HTTP Status, Error Code, User Msg, System Behavior | |
| **Data Processing** | Logical Entity, CRUD, Ownership, Cross-domain ref | |
| **Authorization Intent** | Role, Scope, Condition, Enforcement=Backend | Trace PERM |
| **Postconditions** | State change success/failure | |

#### 3.7 Logical Data Design
- ERD Mermaid
- Logical Entity table: Entity, Attribute, Type, PK/FK/UK, Ownership (Owned/Read-only)
- Cross-domain reference: Entity, Fields, Purpose, FK Direction, Interface Needed

#### 3.8 Authorization Design
- Permission Matrix: Resource × Action × Role per Function
- Data Scope Rules: Admin=All, Manager=Managed, Employee=Self per Function
- Cross-domain scope interface contract (e.g., D01 calls D02 for Manager scope)

#### 3.9 API Overview (Design-Time Contract)
| Method | Path | Summary | Function ID | Logical Request Fields | Logical Response Fields | AuthZ Intent | Error Responses |
|---|---|---|---|---|---|---|---|
| POST | /api/v1/auth/login | User login | BD-D01-FN-01 | username, password | accessToken, refreshToken | Public | 400, 401, 423, 429 |

**Lưu ý**: Chỉ logical fields, **KHÔNG** full JSON schema. Mark as "Design-Time Interface Contract".

#### 3.10 NFR Mapping
| NFR-ID | NFR Requirement | Design Decision | Trace |
|---|---|---|---|
| NFR-D01-01 | Login < 500ms p95 | Cache user lookup, async audit log | RD-D01-LOGIN |

#### 3.11 Dependencies & Impact
- Technical dependencies, Cross-domain dependencies, Impact Analysis (nếu sửa baseline)

#### 3.12 Traceability & Q&A
- Traceability matrix update (11 cols, downstream = Pending)
- Q&A list với Affected BD Function IDs

#### 3.13 Review & Approval Record
- AI Review placeholder, Human Approval placeholder

### Step 4: Consistency Check (PHASE-BD-12)
Verify cross-section:
- Screen Item ↔ API Field ↔ Data Attribute
- Business Rule ↔ Validation ↔ Exception Outcome
- Function ↔ Screen ↔ Flow ↔ Data ↔ API ↔ AuthZ ↔ NFR

### Step 5: Self-Check (PHASE-BD-15 - 17 items)
Chạy `ai/checklists/bd-review-checklist.md` toàn bộ 17 categories:
1. Requirement Coverage
2. Business Accuracy
3. Business Completeness
4. Human Readability
5. Screen Design
6. Processing Flow
7. Business Rules
8. Exception Handling
9. Data Design
10. API Design
11. Authorization
12. Cross-section Consistency
13. Traceability
14. DD Readiness
15. Design Boundary
16. **MVP Scope** (Pass: No feature outside approved MVP)
17. **Open Q&A** (Pass: All blocking Q&A Confirmed)

### Step 6: Save Draft & Handoff
Lưu tại `docs/bd/BD-D{domain}-{shortname}.md`
Handoff riêng tới `review-bd` — **KHÔNG tự nhận reviewer/approval, KHÔNG tự chuyển DD**

---

## 3. Placeholders Definition (Input)

| Placeholder | Mô tả | Ví dụ | Required |
|---|---|---|---|
| `{DOMAIN_ID}` | Domain | `D01`, `D02` | Yes |
| `{SCOPE}` | Phạm vi | `D01 Login Authentication` | Yes |
| `{BD_ID}` | BD artifact ID | `BD-D01-LOGIN` | Yes |
| `{INPUT_RD_PATH}` | Path RD approved | `docs/rd/RD-D01-LOGIN.md` | Yes |
| `{RD_VERSION}` | RD version | `v1.0` | Yes |
| `{INPUT_REQ_QA_PATHS}` | Paths Requirement/Q&A | `docs/requirements/REQ-D01-LOGIN.md`, `docs/qa/QA-D01-LOGIN.md` | Yes |
| `{UPSTREAM_APPROVALS}` | Upstream approvals | See standard placeholders | Yes |
| `{REVISION}` | BD draft version | `v0.1`, `v0.2` | Yes |

---

## 4. Placeholders Definition (Output)

| Placeholder | Mô tả | Ví dụ |
|---|---|---|
| `{OUTPUT_BD_PATH}` | Path BD output | `docs/bd/BD-D01-LOGIN.md` |
| `{FUNCTION_LIST}` | Danh sách Function IDs | `BD-D01-FN-01, BD-D01-FN-02` |
| `{TRACEABILITY_MATRIX}` | Matrix updated | See `prompt-traceability-matrix.md` |
| `{SCREEN_DESIGNS}` | Screen designs | Wireframe, items, events |
| `{API_OVERVIEW_TABLE}` | API Overview table | See Step 3.9 |
| `{LOGICAL_ERD}` | ERD Mermaid | Mermaid code |
| `{PERM_MATRIX_BD}` | Permission Matrix per Function | Resource×Action×Role |
| `{NFR_MAPPING_TABLE}` | NFR mapping | NFR-ID → Design Decision |
| `{REVIEW_REPORT_PATH}` | Review report path | `ai/reviews/bd-d01-login-v0.1.md` |
| `{IMPACT_ANALYSIS}` | Impact Analysis ID | `IA-20261207-002` |

---

## 5. Quality Gates Reference

- `ai/quality-gates.md#bd` — BD gate
- `ai/quality-gates.md#common` — Common gate
- `ai/quality-gates.md#decision` — NEED_HUMAN handling
- `ai/quality-gates.md#approval` — Human Approval requirements

---

## 6. Templates & Contexts Reference

- `ai/templates/bd-template.md` (BD template gốc — bắt buộc)
- `ai/templates/rd-template.md` (RD template để trace)
- `ai/templates/traceability-matrix-template.md`
- `ai/templates/review-report-template.md`
- `ai/templates/impact-analysis-template.md`
- `ai/templates/qa-template.md`
- `ai/rules/phases/bd-rules.md` (All PHASE-BD rules)
- `ai/rules/global/architecture-rules.md` (GLOBAL-ARCH-04)
- `ai/rules/global/security-rules.md`
- `ai/context/design-principles.md` (Design Context)
- `ai/context/business-context.md`
- `ai/context/architecture.md`
- `ai/checklists/bd-review-checklist.md` (17 categories)

---

## 7. Output Specification

**Artifact Created:** `docs/bd/BD-D{domain}-{shortname}.md`

**Contents:**
- Business Overview, Scope, Actors
- Function List với BD-FN-ID
- Overall Flow Mermaid
- Screens & Navigation (wireframe, items, events, transitions)
- Per-Function Design (11 fields each)
- Logical Data Design (ERD, Entity table, Cross-domain ref)
- Authorization Design (Perm Matrix, Data Scope, Cross-domain interface)
- API Overview (Design-Time Contract — logical fields only)
- NFR Mapping
- Dependencies & Impact Analysis
- Traceability Matrix (11 cols, downstream Pending)
- Q&A List
- Review/Approval Record placeholders

**Next Step:** `review-bd` skill → AI Review PASS → Human Approval → `create-dd`

---

## 8. Stop Conditions

- Upstream RD/Requirement/Q&A chưa Human Approve đúng version → FAIL
- Business decision chưa rõ chặn chức năng → ghi Q&A, dừng phần phụ thuộc
- Không sửa approved baseline nếu change chưa duyệt → FAIL
- Thiếu Human Approval BD → không chạy create-dd
- Phát hiện secret/dữ liệu thật → FAIL
- Vi phạm Design Boundary (chứa DD-level detail) → FAIL

---

## Review & Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-PROMPT-CREATE-BD v1.0 / Draft 2026-12-07 | **PENDING** | - | - | - |