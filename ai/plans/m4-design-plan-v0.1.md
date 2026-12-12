# M4 Minimum Design Plan — Coding + Testing Agent MVP (DD → Code → Test → FIX)

| Metadata | Giá trị |
| --- | --- |
| Document ID | PLAN-M4-DESIGN |
| Version / Status | 0.1 / Draft — Pending Independent Review + Human Approval |
| Source | User task "M4 — Coding + Testing Agent MVP", 2026-12-11 Asia/Tokyo |
| Related Documents | `mvp-standard/context.md`, `mvp-standard/rules.md`, `mvp-standard/templates.md`, `mvp-standard/workflow.md`, `mvp-standard/review.md`, `ai/plans/m3-design-plan-v0.1.md`, `ai/context/project-status.md` |
| Domain / Owner | D01 SDLC Agent Workflow / Project Owner |

---

## 1. Mục đích và phạm vi

M4 hoàn thiện workflow **DD → Coding → Testing → CORE FIX** trong Single Agent theo MVP Standard đã Active.

**Runtime M3 đã PASS:** ADK multi-turn session, 6 Approval Gates, Document Tool (`save_document`), Human Approval Contract (`_has_human_approval_evidence`), E2E Smoke Test (13/13 PASS).

**Trong phạm vi M4:**
- (a) Kế hoạch thiết kế tối thiểu này
- (b) **Code Tool** — tạo/sửa source file (Java, TypeScript/React, YAML, SQL) trong workspace boundary
- (c) **Test Tool** — chạy test (Maven/Gradle, npm/vitest/playwright), thu kết quả
- (d) **FIX Loop** — bounded retry: Code → Test → Fix (max 3 vòng) cho task Code/Test
- (e) Phase gate enforcement cho **Code** (cần Design Approval) và **Test** (cần Code Approval)
- (f) E2E Smoke Test trên temp workspace (mock executor, không gọi LLM thật, không sửa HRM thật)
- (g) Cập nhật `ai/context/project-status.md`

**Ngoài phạm vi:** M5 (CI/CD workflow), commit/merge/deploy, sửa test cũ FAIL (PENDING), refactor, audit toàn bộ.

---

## 2. Workflow: Input / Output từng phase (theo `mvp-standard/workflow.md`)

| Phase | Input (bắt buộc, đã approved) | Process | Output | Gate ra phase sau |
| --- | --- | --- | --- | --- |
| **DD** | RD + BD đã Human Approval | Draft implementable contracts/OpenAPI, validation/errors, schema/Flyway, security, test implications, Trace — dùng `ai/templates/dd-template.md` + `openapi-template.md` | DD document (Draft) | SDLC Design Review PASS + **Human Design Approval** (exact version/scope) trước Code |
| **Code** | DD đã Human Design Approval | Implement **chỉ** scope approved; unit tests, build/lint; update Trace Code/Migration — dùng templates Code | Source files + unit tests | **Independent Code Review PASS + Human Approval** exact build trước Test |
| **Test** | Code đã Human Code Approval + AC/design approved + env | Draft TC/coverage từ approved expectations; review/approve cases trước execution; record actual integration/E2E/security results & defects | Test results + defects | **Required checks PASS + Human Code/Test Approval** exact build/results trước CI/CD |
| **FIX Loop** | Test FAIL / build error / lint error | Bounded retry: phân tích lỗi → sửa code/test → chạy lại (max 3 vòng) | Fixed code/tests PASS | Nếu hết vòng vẫn FAIL → report defect, escalate Human |

---

## 3. Human Approval Contract (mở rộng từ M3)

Một approval được công nhận cho gate **Code** hoặc **Test** khi **tất cả** điều kiện M3 §3 đúng, thêm mapping:

| gate_type | Keyword bắt buộc trong Stage/Scope (ít nhất một) |
| --- | --- |
| `code_test` | `code/test` hoặc `code` và `test` |

**Lưu ý:** Design Approval gate (`design` với keyword `design`/`bd`/`dd`) đã implement ở M3, dùng cho gate Code.

---

## 4. Thiết kế implementation (tối thiểu, tái dụng M3)

### 4.1 Code Tool — `agent/tools/code_tool.py`

**Mục đích:** Tạo/sửa source file trong workspace (không chỉ docs).

**Authorized directories (theo `config.security.allowed_dirs`):**
- `backend/` — Java, YAML, SQL, properties
- `frontend/` — TypeScript, TSX, CSS, HTML
- `docs/` — Markdown (overlap với save_document, ưu tiên save_document cho artifacts)

**Security:**
- Workspace root enforcement (kế thừa `BaseTool._validate_path`)
- Blocked patterns: `.env`, `secrets.yaml`, `.git`, `node_modules`, `__pycache__`, `.venv`
- **Không** overwrite mặc định (`overwrite=false`); phải explicit `overwrite=true`

**Parameters:**
```json
{
  "path": "string (relative from workspace root, e.g., backend/src/main/java/com/hrm/auth/Account.java)",
  "content": "string",
  "overwrite": "boolean (default: false)"
}
```

**Returns:** `ToolResult` với `path`, `size_bytes`, `lines`, `overwritten`.

### 4.2 Test Tool — `agent/tools/test_tool.py`

**Mục đích:** Chạy test và trả kết quả có cấu trúc.

**Commands per project type (detect từ workspace):**
- **Backend:** `./mvnw test -Dtest=...` hoặc `./mvnw verify` (profile `integration` cho Testcontainers)
- **Frontend:** `npm test` (vitest), `npm run test:e2e` (playwright), `npm run lint`

**Parameters:**
```json
{
  "project": "backend | frontend | all",
  "target": "string (optional: specific test class/file, e.g., AccountServiceTest)",
  "profile": "string (optional: Maven profile, e.g., integration)",
  "timeout_seconds": "integer (default: 120)"
}
```

**Returns:** `ToolResult` với:
```json
{
  "success": true,
  "summary": "Tests run: 12, Failures: 0, Errors: 0, Skipped: 0",
  "details": [
    {"class": "AccountServiceTest", "method": "testLogin", "status": "PASS", "duration_ms": 45},
    ...
  ],
  "build_output": "...",
  "exit_code": 0
}
```

### 4.3 FIX Loop — trong `agent/core/agent.py`

**Logic:** Khi task type là `code` hoặc `test` và executor trả về lỗi (build fail, test fail, lint fail):

1. Agent nhận lỗi từ `AgentResult.error` hoặc `content`
2. Tự động phân tích: đọc file liên quan, hiểu lỗi
3. Sử dụng `code_tool` sửa file
4. Gọi `test_tool` verify
5. Lặp tối đa **3 vòng** (`max_fix_loops = 3` trong config)
6. Nếu hết vòng vẫn FAIL → return `AgentResult` với `execution_result=ExecutionResult.MAX_RETRIES`, ghi rõ defect còn lại

**Config mới:** `execution.max_fix_loops` (default: 3)

### 4.4 Phase Gate Enforcement (mở rộng `_check_phase_gate`)

Thêm/giữ logic hiện có:

| Task keyword | Gate check | Approval type needed |
| --- | --- | --- |
| `code`, `implement`, `develop`, `write code`, `test case`, `unit test` | `_has_human_approval_evidence('design')` | Design Approval (BD/DD) |
| `ci`, `cd`, `deploy`, `pipeline`, `release` | `_has_human_approval_evidence('code_test')` | Code/Test Approval |

**Không thay đổi:** Logic Analysis/RD/BD gates đã PASS M3.

### 4.5 Wire tools vào `SDLCBaseAgent.run()`

Trong `available_tools` (line 130 `agent/core/agent.py`):
```python
available_tools = [
    'list_files', 'read_file', 'search_files', 'load_standard',
    'save_document', 'code_tool', 'test_tool'
]
```

Tool registry (`agent/tools/__init__.py`) thêm:
```python
from .code_tool import create_code_tool, CodeTool
from .test_tool import create_test_tool, TestTool
```

---

## 5. E2E Smoke Test (temp workspace, mock executor, không gọi LLM thật, không sửa HRM thật)

| # | Kịch bản | Kỳ vọng |
| --- | --- | --- |
| F1 | Task **Code** có Design Approval trong temp `ai/approvals/` + mock executor trả success | Gate PASS, executor được gọi, `code_tool` có thể ghi file backend/frontend |
| F2 | Task **Code** **không** có Design Approval | BLOCKED — Phase gate blocked |
| F3 | Task **Test** có Code Approval + mock executor trả test PASS | Gate PASS, `test_tool` chạy, return structured result |
| F4 | Task **Test** không có Code Approval | BLOCKED |
| F5 | `code_tool` ghi file backend (Java), frontend (TSX), bị chặn khi ghi ngoài allowed_dirs | Thành công trong boundary; từ chối ngoài boundary |
| F6 | `code_tool` overwrite=false bị chặn khi file tồn tại; overwrite=true thành công | Enforce overwrite protection |
| F7 | `test_tool` chạy Maven/npm trên temp project (mock), trả kết quả PASS/FAIL có cấu trúc | Parse output thành ToolResult chuẩn |
| F8 | **FIX Loop**: mock executor lần 1 trả build error → agent sửa code → lần 2 PASS (≤ 3 vòng) | Loop hoạt động, bounded 3 vòng |
| F9 | **FIX Loop**: hết 3 vòng vẫn FAIL → return MAX_RETRIES, defect rõ ràng | Bounded retry enforced |

---

## 6. Traceability

| Requirement | Q&A | RD / AC | BD | DD / API | Code / Migration | Test Case | Execution Result | Review / Approval Evidence | Coverage / Gap |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PLAN-M4-DESIGN (mục 2–4) | N/A — contract mở rộng từ M3 | Pending | Pending | Pending | `code_tool.py`, `test_tool.py`, `_check_phase_gate`, FIX loop | `agent/tests/test_m4_workflow.py` | NOT RUN | Pending Independent Review + Human Approval | DD→Code→Test→FIX + 2 gate mappings |

---

## 7. Review and Human Approval

| Target | AI Review | Human Decision | Approver / Timestamp | Evidence / Scope |
| --- | --- | --- | --- | --- |
| PLAN-M4-DESIGN 0.1 | Pending Independent Review | Pending | Pending | Kế hoạch này; M4 implementation theo mục 4–5; không tự phê duyệt |

---

## 8. Blocker và PENDING dự kiến

- **Blocker bắt buộc:** Human Design Approval cho DD artifact (REQ/Q&A/RD/BD/DD) — M4 chỉ implement cơ chế kiểm chứng, không tạo approval giả.
- **Blocker bắt buộc:** Human Code/Test Approval cho build/results exact — M4 chỉ implement gate.
- **PENDING:** test cũ FAIL do stale mocks (14 tests từ M2.A), coverage mở rộng, M5 workflow.
- **PENDING:** Real LLM integration cho Code/Test tasks (smoke test dùng mock executor).