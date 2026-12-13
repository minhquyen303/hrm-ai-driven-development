# M5 Minimum Design Plan — Login End-to-End MVP (Analysis → RD → BD → DD → Code → Test)

| Metadata | Giá trị |
| --- | --- |
| Document ID | PLAN-M5-DESIGN |
| Version / Status | 0.1 / Draft — Pending Independent Review + Human Approval |
| Source | User task "M5 — Login End-to-End MVP", 2026-12-11 Asia/Tokyo |
| Related Documents | `mvp-standard/context.md`, `mvp-standard/rules.md`, `mvp-standard/templates.md`, `mvp-standard/workflow.md`, `mvp-standard/review.md`, `ai/plans/m3-design-plan-v0.1.md`, `ai/plans/m4-design-plan-v0.1.md`, `ai/context/project-status.md`, `pilot/d01-login/*.md` |
| Domain / Owner | D01 Authentication & Authorization — Login Function / Project Owner |

---

## 1. Mục đích và phạm vi

M5 kiểm chứng **toàn bộ SDLC Agent workflow** qua nghiệp vụ **Login (D01)** — từ Analysis đến Test.

**Runtime M3/M4 đã PASS:** ADK multi-turn, 6 Approval Gates, `save_document`, `code_tool`, `test_tool`, FIX loop, Human Approval Contract.

**Trong phạm vi M5:**
- (a) Kế hoạch thiết kế tối thiểu này
- (b) **Workflow Login E2E** sử dụng Agent/Tools hiện có
- (c) **Gate compliance check** — xác định approval nào còn thiếu
- (d) **Mock E2E run** trên temp workspace (không sửa HRM thật, không gọi LLM thật)
- (e) **Real LLM demo** (nếu API key có sẵn) cho một task đại diện
- (f) Cập nhật `ai/context/project-status.md`

**Ngoài phạm vi:** M6 (CI/CD), commit/merge/deploy, sửa test cũ FAIL (PENDING), refactor, audit.

---

## 2. Trạng thái Artifact D01 Login (theo `project-status.md` + `pilot/d01-login/`)

| Artifact | Pilot Version | Status | Approval Evidence (trong `ai/approvals/`) | Gate tiếp theo |
| --- | --- | --- | --- | --- |
| **REQ-D01-AUTH** | v0.1 (pilot) | Draft | ❌ Không có file approval | Need AI Review + Human Approval → RD |
| **QA-D01-AUTH** | v0.1 (pilot) | Draft (3/4 answered, QA-D01-23 open) | ❌ Không có file approval | Need AI Review + Human Approval → RD |
| **PERM-D01-AUTH** | - | (referenced) | ❌ Không có file approval | Referenced by BD |
| **RD-D01-AUTH** | v0.1 (pilot) | Draft | ❌ Không có file approval | Need AI Review + **Human Requirement Approval** → BD/DD |
| **BD-D01-AUTH** | v0.1 (pilot) | Draft | ❌ Không có file approval | Need BD Review PASS + **Human Approval** → DD |
| **DD-D01-AUTH** | v0.1 (pilot) | Draft | ❌ Không có file approval | Need SDLC Design Review PASS + **Human Design Approval** → Code |
| **Code D01** | - | ❌ Not Created | N/A | Need Code Review PASS + **Human Code Approval** → Test |
| **Test D01** | - | ❌ Not Created | N/A | Need Test Review PASS + **Human Test Approval** → CI/CD |

**Q&A Open blocking:** QA-D01-23 (Unknown email login failure counter) — chặn brute-force detail ở DD/Code.

---

## 3. Human Approval Contract — Gate Mapping cho D01 Login

| Gate | Phase transition | Required Approval Scope (Stage/Scope/Version) | Keyword mapping (từ `_has_human_approval_evidence`) |
| --- | --- | --- | --- |
| **Analysis** | Analysis → RD | `Analysis/Q&A Human Approval — REQ-D01-AUTH v0.1 + QA-D01-AUTH v0.1` | `analysis` hoặc (`requirement` và `q&a`/`qa`) |
| **Requirement** | RD → BD/DD | `Requirement Approval — RD-D01-AUTH v0.1` | `rd` hoặc `requirement approval` |
| **Design** | BD/DD → Code | `Design Review — BD-D01-AUTH v0.1 + DD-D01-AUTH v0.1` | `design` hoặc `bd` hoặc `dd` |
| **Code/Test** | Code → Test | `Code/Test Review — Code D01 v0.1` | `code/test` hoặc `code` và `test` |

**Fail-closed:** Thiếu approval nào → task bị BLOCKED. Không suy diễn.

---

## 4. Workflow Login E2E (theo `mvp-standard/workflow.md`)

| Phase | Input | Agent Task (prompt) | Output (saved via `save_document`/`code_tool`) | Gate Check |
| --- | --- | --- | --- | --- |
| **Analysis** | Business need (Login MVP) | "Analyze Login requirements per REQ template" | `docs/analysis/REQ-D01-AUTH.md`, `docs/analysis/QA-D01-AUTH.md` | — (Analysis không có gate trước) |
| **RD** | Approved REQ + Q&A | "Create RD for Login per RD template" | `docs/rd/RD-D01-AUTH.md` | **Analysis Approval** (gate `analysis`) |
| **BD** | Approved RD | "Create BD for Login per BD template" | `docs/bd/BD-D01-AUTH.md` | **Requirement Approval** (gate `requirement`) |
| **DD** | Approved BD | "Create DD + OpenAPI for Login per DD template" | `docs/design/DD-D01-AUTH.md`, `docs/design/OpenAPI-D01-AUTH.md` | **Design Approval** (gate `design`) |
| **Code** | Approved DD | "Implement Login backend + frontend per DD" | `backend/src/...`, `frontend/src/...` | **Design Approval** (gate `design`) |
| **Test** | Approved Code | "Write and run tests for Login per Test template" | `backend/src/test/...`, `frontend/src/test/...` | **Code Approval** (gate `code_test`) |

**QA-D01-23 handling:** Nếu QA-D01-23 vẫn Open khi đến DD/Code → Agent ghi chú "DECISION NEEDED" ở brute-force detail, dùng default an toàn (chỉ đếm existing accounts), escalate Human.

---

## 5. M5 E2E Smoke Test (Mock + Real LLM)

### 5.1 Mock Test (chạy trong CI/test, không gọi LLM thật)

| # | Kịch bản | Kỳ vọng |
| --- | --- | --- |
| G1 | **Gate check Analysis**: Task RD với Analysis Approval trong temp `ai/approvals/` | PASS — `_has_human_approval_evidence('analysis')` = True |
| G2 | **Gate check RD**: Task BD với Requirement Approval | PASS — `_has_human_approval_evidence('requirement')` = True |
| G3 | **Gate check BD**: Task DD với Design Approval (BD+DD) | PASS — `_has_human_approval_evidence('design')` = True |
| G4 | **Gate check Code**: Task Code với Design Approval | PASS — `_has_human_approval_evidence('design')` = True |
| G5 | **Gate check Test**: Task Test với Code Approval | PASS — `_has_human_approval_evidence('code_test')` = True |
| G6 | **Missing gate**: Task Code **không** có Design Approval | BLOCKED — Phase gate blocked |
| G7 | **Full workflow mock**: Analysis→RD→BD→DD→Code→Test với mock executor trả success mỗi bước | 6 tasks success, `save_document`/`code_tool` được gọi đúng thư mục |

### 5.2 Real LLM Demo (chỉ khi `GEMINI_API_KEY` có sẵn)

| # | Kịch bản | Kỳ vọng |
| --- | --- | --- |
| R1 | Task **"Analyze Login requirements"** (Analysis phase) | Agent chạy LLM thật, tạo REQ/Q&A draft, lưu `docs/analysis/` |
| R2 | Task **"Create RD for Login"** (RD phase, cần Analysis Approval) | Với Analysis Approval → Agent chạy LLM thật, tạo RD draft, lưu `docs/rd/` |

---

## 6. Traceability

| Requirement | Q&A | RD / AC | BD | DD / API | Code / Migration | Test Case | Execution Result | Review / Approval Evidence | Coverage / Gap |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PLAN-M5-DESIGN (mục 2–5) | N/A | Pending | Pending | Pending | `agent/tests/test_m5_workflow.py` | Mock: G1-G7; Real: R1-R2 | NOT RUN | Pending Independent Review + Human Approval | Full Login E2E + 4 gate mappings |

---

## 7. Review and Human Approval

| Target | AI Review | Human Decision | Approver / Timestamp | Evidence / Scope |
| --- | --- | --- | --- | --- |
| PLAN-M5-DESIGN 0.1 | Pending Independent Review | Pending | Pending | Kế hoạch này; M5 implementation theo mục 4–5; không tự phê duyệt |

---

## 8. Blocker và PENDING

- **Blocker bắt buộc:** Human Approval cho từng artifact D01 (REQ/Q&A/RD/BD/DD/Code/Test) — M5 chỉ chạy workflow, không tạo approval giả.
- **Blocker Q&A:** QA-D01-23 (Unknown email counter) — cần Human answer trước DD/Code brute-force detail.
- **PENDING:** test cũ FAIL do stale mocks (14 tests từ M2.A), M6 workflow, CI/CD pipeline, deployment.
- **PENDING:** Real LLM demo phụ thuộc `GEMINI_API_KEY` có sẵn.