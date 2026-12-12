# M3 Minimum Design Plan — SDLC Agent Workflow (Analysis → RD → BD → DD)

| Metadata | Giá trị |
| --- | --- |
| Document ID | PLAN-M3-DESIGN |
| Version / Status | 0.1 / Draft — Pending Independent Review + Human Approval |
| Source | User task "M3 — Unblock & Complete", 2026-12-11 Asia/Tokyo |
| Related Documents | `mvp-standard/context.md`, `mvp-standard/rules.md`, `mvp-standard/templates.md`, `mvp-standard/workflow.md`, `mvp-standard/review.md`, `ai/reviews/mvp-standard-m1.4b-post-merge-verification-v0.1.md` (activation evidence), `ai/approvals/mvp-standard-v0.1-human-approval.md` |
| Domain / Owner | D01 SDLC Agent Workflow / Project Owner |

---

## 1. Mục đích và phạm vi

M3 hoàn thiện workflow Analysis → RD → BD → DD trong Single Agent theo MVP Standard đã Active. Runtime (ADK), 6 Approval Gates và Document Tool (`save_document`) đã PASS ở M2/M3-recovery; blocker còn lại là **thiếu Design Plan** và **Human Approval Contract** — tức `_has_human_approval_evidence()` trong `agent/core/agent.py:202-215` luôn trả `False`, khiến mọi gate sau Analysis bị BLOCKED vô thời hạn, kể cả khi Human Approval thật đã tồn tại trong `ai/approvals/`.

**Trong phạm vi M3:** (a) kế hoạch thiết kế tối thiểu này; (b) Human Approval Contract (mục 3) và implementation của nó trong `_has_human_approval_evidence()`; (c) wire `save_document` vào `SDLCBaseAgent.run()`; (d) E2E Smoke Test trên temp workspace; (e) cập nhật `ai/context/project-status.md`.

**Ngoài phạm vi:** M4 (Code/Test/CI-CD workflow), commit/merge/deploy, sửa các test cũ đang FAIL do stale mock (PENDING), refactor.

## 2. Workflow: Input / Output từng phase (theo `mvp-standard/workflow.md` và `templates.md`)

| Phase | Input (bắt buộc, đã approved) | Process | Output | Gate ra phase sau |
| --- | --- | --- | --- | --- |
| **Analysis** | Nhu cầu Login MVP đã source (requirement gốc/Q&A nguồn) | Trích REQ FR/NFR/BR/CON/DR; nhận diện gap; draft Q&A; chỉ consolidate câu trả lời đã Confirmed — dùng `standards/analysis/templates.md` | REQ document + Q&A log | Requirement AI Review PASS + Human Approval của REQ; Q&A AI Review PASS + Human Approval (subgate riêng, không gộp) |
| **RD** | REQ + Q&A đã approved theo gate trên | Draft RD **business-only**: UC/BR/AC/NFR/logical data/permissions, Trace 10 cột, open issues — dùng `standards/rd/templates.md`. **Không** endpoint/schema/SQL/class/component/transaction/detailed security | RD document (Draft) | RD AI Review PASS + **Human Requirement Approval** đúng exact version/scope trước mọi BD/DD |
| **BD** | RD đã Human Requirement Approval + kiến trúc approved | Draft behavior/screens/flows/logical data/API overview/authorization/Trace — dùng `ai/templates/bd-template.md`. Chi tiết contract/schema thuộc DD | BD document (Draft) | BD review PASS + Human Approval trước DD |
| **DD** | RD + BD đã approved | Draft implementable contracts/OpenAPI, validation/errors, schema/Flyway, security, test implications, Trace — dùng `ai/templates/dd-template.md` + `openapi-template.md` | DD document (Draft) | SDLC Design Review PASS (bao phủ RD-consistency, BD, DD) + Human Design Approval trước Code |

Nguyên tắc giữ nguyên từ Standard: grouping work không waive subgate; Grouping BD/DD không bỏ BD gate; AI PASS/self-check/CI green không bao giờ thay Human Approval (`mvp-standard/rules.md` mục 3, `workflow.md` bảng Input and process).

## 3. Human Approval Contract

Một approval được công nhận cho một gate khi **tất cả** điều kiện sau đúng (đối chiếu `mvp-standard/workflow.md` "Output and handoff" và các approval record hiện có trong `ai/approvals/`, ví dụ `mvp-standard-v0.1-human-approval.md` §1 theo PHASE-REVIEW-08):

1. **Vị trí**: file `.md` trong `ai/approvals/` của repo.
2. **Đủ 7 trường** (không được chứa `Pending`): Stage/Scope/Version; Approver; Timestamp + Timezone; Decision; Review Link; Evidence; Exact Version/Scope.
3. **Decision = APPROVE** tường minh.
4. **Review Link** trỏ tới review report tồn tại trong repo.
5. **Gate mapping theo Stage/Scope** (không suy diễn từ tên file):
   - gate `analysis` (trước RD): scope nhắc Analysis/Q&A hoặc Requirement+Q&A approval;
   - đóng góp: hai subgate REQ và Q&A đều phải có approval riêng;
   - gate `requirement` (trước BD/DD): scope nhắc RD/Requirement Approval và version khớp artifact được yêu cầu;
   - gate `design` (trước Code): scope nhắc Design/BD/DD approval;
   - gate `code_test` (trước CI/CD): scope nhắc Code/Test approval.
6. **Thiếu/trống/không khớp bất kỳ điều kiện nào → gate BLOCKED** (fail-closed). Không bao giờ suy diễn approval từ silence/CI/AI review.

Artifact version/hash: approval phải ghi exact version (và hash/manifest khi review yêu cầu) — thay đổi artifact sau approval cần re-approval (`GLOBAL-CM-11` đã áp dụng ở M1/M2 evidence chain).

## 4. Thiết kế implementation (tối thiểu, không làm lại phần PASS)

### 4.1 `_has_human_approval_evidence(gate_type)` trong `agent/core/agent.py`

Thay bản stub luôn-False bằng kiểm chứng thật theo Contract mục 3:

- Quét `ai/approvals/*.md` dưới `repo_root`.
- Với mỗi file: parse các field Stage/Scope, Approver, Timestamp, Decision, Review Link, Evidence, Exact Version/Scope.
- Nhận diện approval cho `gate_type` khi: đủ field không-Pending; Decision APPROVE; Review Link tồn tại; Stage/Scope khớp keyword của gate_type (mapping mục 3.5).
- Trả `True` ngay khi tìm thấy ít nhất một record hợp lệ; ngược lại `False` (fail-closed).
- Không tạo/sửa approval record nào trong quá trình kiểm chứng — hàm chỉ đọc.

Keyword mapping (lowercase, khớp trên Stage/Scope + Exact Version/Scope):

| gate_type | Keyword bắt buộc trong scope (ít nhất một) |
| --- | --- |
| `analysis` | `analysis` hoặc (`requirement` và `q&a`/`qa`) |
| `requirement` | `rd` hoặc `requirement approval` |
| `design` | `design` hoặc `bd` hoặc `dd` |
| `code_test` | `code/test` hoặc `code` và `test` |

Lưu ý chống false-positive: `requirement` trong `analysis` gate yêu cầu thêm `q&a` để tránh nhầm RD approval thành Analysis approval.

### 4.2 Wire `save_document`

`SDLCBaseAgent.run()` hiện truyền `available_tools = ['list_files', 'read_file', 'search_files', 'load_standard']`. Thêm `'save_document'` (tool đã registered trong `agent/tools/__init__.py:47` và chỉ ghi vào `docs/analysis|rd|bd|design|qa`, chặn overwrite mặc định). `save_document` qua ADK `create_root_agent` cũng đã sẵn (registry đầy đủ 5 tools). Không thay đổi logic tool.

### 4.3 Không thay đổi

- Phase gate logic trong `_check_phase_gate` (đã PASS 6 test) — chỉ thay nguồn evidence.
- Security enforcer, quota, session, routing — giữ nguyên.
- Mọi approval record hiện có trong `ai/approvals/` — chỉ đọc.
- Các test cũ FAIL (stale mock signatures) — PENDING, không sửa trong M3.

## 5. E2E Smoke Test (temp workspace, không gọi LLM thật, không tạo approval giả trong repo)

| # | Kịch bản | Kỳ vọng |
| --- | --- | --- |
| E1 | Approval record hợp lệ cho `analysis` gate trong temp `ai/approvals/` + task RD | Gate PASS, executor được gọi (mock) |
| E2 | Không có approval nào + task BD | BLOCKED — Phase gate blocked (regression của hành vi cũ) |
| E3 | Approval thiếu field / Decision ≠ APPROVE / Review Link không tồn tại | Không được công nhận (fail-closed) |
| E4 | Approval cho gate khác (vd `design`) được dùng cho task BD (cần `requirement`) | BLOCKED — mapping đúng gate |
| E5 | `save_document` ghi `docs/rd/...`, `docs/bd/...`, `docs/design/...` vào temp workspace | Thành công; ghi ngoài authorized dirs bị từ chối; overwrite khi đã tồn tại bị từ chối khi `overwrite=false` |
| E6 | Chuỗi Analysis → RD (có approval) → BD (có thêm requirement approval) với mock executor | Cả hai task thành công, chứng minh progression không bị chặn cứng |

## 6. Traceability

| Requirement | Q&A | RD / AC | BD | DD / API | Code / Migration | Test Case | Execution Result | Review / Approval Evidence | Coverage / Gap |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PLAN-M3-DESIGN (mục 2–3) | N/A — contract theo Standard hiện có | Pending | Pending | Pending | `agent/core/agent.py` (`_has_human_approval_evidence`, tools list) | `agent/tests/test_m3_workflow.py` | NOT RUN | Pending Independent Review + Human Approval | Analysis→RD→BD→DD + 4 gate mappings |

## 7. Review and Human Approval

| Target | AI Review | Human Decision | Approver / Timestamp | Evidence / Scope |
| --- | --- | --- | --- | --- |
| PLAN-M3-DESIGN 0.1 | Pending Independent Review | Pending | Pending | Kế hoạch này; M3 implementation theo mục 4–5; không tự phê duyệt |

## 8. Blocker và PENDING dự kiến

- **Blocker bắt buộc còn lại ngoài M3**: Human Approval thật cho từng artifact Login (REQ/Q&A/RD/BD/DD) — M3 chỉ implement cơ chế kiểm chứng, không tạo approval giả.
- **PENDING**: test cũ FAIL do stale mocks (14 tests), coverage mở rộng, M4 workflow.
