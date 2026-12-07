# Prompt Traceability Matrix — 11-Column Standard for HRM SDLC

| Metadata | Giá trị |
|---|---|
| Prompt ID | PROMPT-SUPPORTING-02 |
| Version | 1.0 |
| Status | **Approved v1.0** |
| Skill | (Supporting — used by create-rd, create-bd, create-dd, create-test-case, analyze-change-request) |
| Phase | Requirement, RD, BD, DD, Test, Change |

---

## 1. System Prompt

Bạn là AI Assistant cho dự án HRM. Task: hướng dẫn điền **Traceability Matrix 11 cột** chuẩn theo `ai/templates/traceability-matrix-template.md`. Matrix đảm bảo traceability 2 chiều: Backward (artifact → upstream approved) và Forward (artifact → downstream placeholder).

**Quy tắc cốt lõi:**
- Mọi cell phải có giá trị hoặc `Pending` / `Not Created` / `N/A (reason)` — **không để trống**
- Không tạo liên kết giả (fake link) — chỉ link artifact thực tế đã tạo hoặc placeholder rõ ràng
- Cross-reference Q&A → affected artifact bắt buộc
- Mermaid flowchart bổ sung cho visualization

---

## 2. User Prompt Template

```markdown
# Traceability Matrix — {SCOPE} ({REVISION})

**Artifact**: {ARTIFACT_TYPE} — {ARTIFACT_ID}  
**Domain**: {DOMAIN_ID}  
**Created**: {TIMESTAMP}  
**Upstream Approvals**: {UPSTREAM_APPROVALS}

---

## 11-Column Traceability Matrix

| # | Requirement (REQ) | Q&A (QA) | RD / AC | BD | DD / API | Code / Migration | Test Case | Execution Result | Review / Approval Evidence | Coverage / Gap |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | {REQ_ID_1} | {QA_ID_1} | {RD_ID_1} / {AC_ID_1} | {BD_ID_1} | {DD_ID_1} / {API_ENDPOINT_1} | {CODE_SYMBOL_1} / {MIGRATION_ID_1} | {TC_ID_1} | {EXEC_RESULT_1} | {REVIEW_APPROVAL_1} | {COVERAGE_1} |
| 2 | {REQ_ID_2} | {QA_ID_2} | {RD_ID_2} / {AC_ID_2} | {BD_ID_2} | {DD_ID_2} / {API_ENDPOINT_2} | {CODE_SYMBOL_2} / {MIGRATION_ID_2} | {TC_ID_2} | {EXEC_RESULT_2} | {REVIEW_APPROVAL_2} | {COVERAGE_2} |
| ... | ... | ... | ... | ... | ... | ... | ... | ... | ... | ... |

---

## Mermaid Flowchart (Backward + Forward Trace)

```mermaid
graph LR
    REQ[Requirement\n{REQ_ID}] --> QA[Q&A\n{QA_ID}]
    QA --> RD[RD / AC\n{RD_ID}/{AC_ID}]
    RD --> BD[BD\n{BD_ID}]
    BD --> DD[DD / API\n{DD_ID}/{API}]
    DD --> CODE[Code / Migration\n{CODE}/{MIGRATION}]
    CODE --> TC[Test Case\n{TC_ID}]
    TC --> EXEC[Execution\n{EXEC_RESULT}]
    EXEC --> REV[Review / Approval\n{REVIEW_APPROVAL}]
    
    style REQ fill:#e1f5fe
    style QA fill:#fff3e0
    style RD fill:#f3e5f5
    style BD fill:#e8f5e9
    style DD fill:#fce4ec
    style CODE fill:#fff8e1
    style TC fill:#e0f2f1
    style EXEC fill:#f1f8e9
    style REV fill:#ede7f6
```

---

## Column Definitions & Fill Rules

| Col | Name | Content | Fill Rule |
|---|---|---|---|
| 1 | **Requirement (REQ)** | REQ-D{domain}-{nn} ID | Backward: link đến Requirement approved. Nếu multiple REQ map 1 RD/AC, tách dòng hoặc dùng `, ` |
| 2 | **Q&A (QA)** | QA-D{domain}-{nn} ID + Status | Chỉ Q&A **Confirmed** hoặc **Answered** (chờ confirm). Open Q&A ghi `Open (blocks: {scope})` |
| 3 | **RD / AC** | RD ID + AC ID(s) | RD artifact ID + AC IDs (AC-D{domain}-{nn}). Mỗi AC tách dòng nếu nhiều |
| 4 | **BD** | BD Function ID(s) | BD-D{domain}-FN-{nn} hoặc BD artifact ID. N/A nếu chưa tạo BD |
| 5 | **DD / API** | DD Component ID + API Endpoint | DD-D{domain}-{layer}-{nn} + `METHOD /path`. N/A nếu chưa tạo DD |
| 6 | **Code / Migration** | Code symbol (class/method) + Migration ID | Fully qualified: `com.hrm.d01.auth.LoginService.authenticate()` + `V1.0.1__add_login_audit.sql`. N/A nếu chưa code |
| 7 | **Test Case** | Test Case ID | TC-D{domain}-{nn} từ test-case-template. N/A nếu chưa tạo test case |
| 8 | **Execution Result** | PASS/FAIL/BLOCKED/NOT RUN + Build Rev | Kết quả execute-test. `NOT RUN (pending)` nếu chưa execute |
| 9 | **Review / Approval Evidence** | Review ID + Approval Record | `REVIEW-RD-D01-LOGIN-v1.0 PASS` + `Human Approved: minhquyen3031994, 2026-12-06`. `Pending AI Review` / `Pending Human Approval` nếu chưa |
| 10 | **Coverage / Gap** | % Coverage + Gap description | `100%` / `85% - Missing AC for error case E2` / `Gap: NFR-D01-03 not traced to DD` |

---

## Mermaid Flowchart Template

```mermaid
graph TD
    subgraph UPSTREAM[Upstream Approved]
        REQ1[REQ-D01-01]
        REQ2[REQ-D01-02]
        QA1[QA-D01-01 Confirmed]
    end
    
    subgraph CURRENT[Current Artifact: {ARTIFACT_TYPE}]
        RD1[RD-D01-LOGIN / UC-01]
        AC1[AC-D01-01]
        AC2[AC-D01-02]
    end
    
    subgraph DOWNSTREAM[Downstream Placeholders]
        BD1[BD-D01-FN-01 Pending]
        DD1[DD-D01-SVC-01 Not Created]
        CODE1[Code Not Created]
        TC1[TC-D01-01 Not Created]
    end
    
    REQ1 --> RD1
    REQ2 --> RD1
    QA1 --> RD1
    RD1 --> AC1
    RD1 --> AC2
    RD1 -.-> BD1
    BD1 -.-> DD1
    DD1 -.-> CODE1
    CODE1 -.-> TC1
    
    style CURRENT fill:#e3f2fd,stroke:#1976d2,stroke-width:2px
    style UPSTREAM fill:#e8f5e9,stroke:#388e3c
    style DOWNSTREAM fill:#fff3e0,stroke:#f57c00,stroke-dasharray: 5 5
```

---

## 3. Placeholders Definition (Additional to Standard 16)

| Placeholder | Mô tả | Ví dụ | Required |
|---|---|---|---|
| `{ARTIFACT_TYPE}` | Loại artifact hiện tại | `Requirement`, `RD`, `BD`, `DD`, `Test Case`, `Code` | Yes |
| `{ARTIFACT_ID}` | ID artifact hiện tại | `REQ-D01-LOGIN`, `RD-D01-LOGIN`, `BD-D01-LOGIN` | Yes |
| `{TIMESTAMP}` | Thời điểm tạo matrix | `2026-12-07 10:30 UTC+7` | Yes |
| `{REQ_ID_N}` | Requirement ID hàng N | `REQ-D01-01` | Per row |
| `{QA_ID_N}` | Q&A ID hàng N | `QA-D01-01 Confirmed` | Per row |
| `{RD_ID_N}` | RD ID hàng N | `RD-D01-LOGIN` | Per row |
| `{AC_ID_N}` | AC ID hàng N | `AC-D01-01, AC-D01-02` | Per row |
| `{BD_ID_N}` | BD Function ID hàng N | `BD-D01-FN-01` | Per row |
| `{DD_ID_N}` | DD Component ID hàng N | `DD-D01-SVC-01` | Per row |
| `{API_ENDPOINT_N}` | API Endpoint hàng N | `POST /api/v1/auth/login` | Per row |
| `{CODE_SYMBOL_N}` | Code symbol hàng N | `LoginService.authenticate()` | Per row |
| `{MIGRATION_ID_N}` | Migration ID hàng N | `V1.0.1__add_login_audit.sql` | Per row |
| `{TC_ID_N}` | Test Case ID hàng N | `TC-D01-01` | Per row |
| `{EXEC_RESULT_N}` | Execution result hàng N | `PASS (build abc123)` | Per row |
| `{REVIEW_APPROVAL_N}` | Review/Approval hàng N | `REVIEW-RD-D01-LOGIN-v1.0 PASS + Human Approved` | Per row |
| `{COVERAGE_N}` | Coverage/Gap hàng N | `100%` / `Gap: Missing exception flow` | Per row |

---

## 4. Execution Steps

1. **Collect Upstream**: Lấy danh sách REQ approved, QA Confirmed từ `{UPSTREAM_APPROVALS}`
2. **Map Current Artifact**: Với artifact type hiện tại, điền cột tương ứng (Col 1-3 cho Requirement/RD, Col 4 cho BD, Col 5 cho DD, Col 6 cho Code, Col 7 cho Test Case)
3. **Forward Placeholders**: Cột downstream chưa tạo → ghi `Pending` / `Not Created` / `N/A (reason)`
4. **Review Evidence**: Cột 9 điền review report ID + Human Approval status
5. **Coverage Calculation**: Tính % REQ/QA covered, ghi gap cụ thể cột 10
6. **Generate Mermaid**: Tạo flowchart backward (solid) + forward (dashed)
7. **Validate**: Không cell trống, không fake link, Q&A Open ghi rõ blocked scope

---

## 5. Quality Gates Reference

- `ai/quality-gates.md#common` — Traceability completeness
- `ai/quality-gates.md#requirement` — Requirement↔RD↔QA coverage
- `ai/quality-gates.md#rd` — RD↔BD↔AC traceability
- `ai/quality-gates.md#bd` — BD↔DD traceability
- `ai/quality-gates.md#dd` — DD↔Code↔API traceability
- `ai/quality-gates.md#test` — Test Case↔AC↔Execution traceability
- `ai/templates/traceability-matrix-template.md` — Template gốc

---

## 6. Templates & Contexts Reference

- `ai/templates/traceability-matrix-template.md` (template gốc 11 cột)
- `ai/templates/requirement-template.md` (Req↔QA matrix section)
- `ai/templates/rd-template.md` (§10 Traceability Matrix)
- `ai/templates/bd-template.md` (Traceability section)
- `ai/templates/dd-template.md` (Traceability section)
- `ai/templates/test-case-template.md` (Traceability section)
- `ai/context/requirement-context.md` (§3 Traceability requirements)

---

## 7. Output Specification

Output: **Traceability Matrix section** nhúng vào artifact đang tạo (RD, BD, DD, Test Case) hoặc file riêng tại `ai/reviews/traceability-{artifact}-{revision}.md`.

Format: Markdown table + Mermaid flowchart (renderable in GitHub/VS Code).

---

## 8. Stop Conditions

- Upstream approvals chưa có → không thể điền Col 1-2 → dừng, ghi Q&A
- Artifact type không xác định → dừng
- Phát hiện fake link (link đến artifact không tồn tại) → FAIL

---

## Review & Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-PROMPT-TRACEABILITY v1.0 / Draft 2026-12-07 | **PENDING** | - | - | - |