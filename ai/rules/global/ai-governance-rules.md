# AI Governance Rules — HRM

| Metadata | Giá trị |
|---|---|
| Document ID | GLOBAL-AI-GOV |
| Version | 1.3 |
| Status | **Approved — Baseline** |
| Related Documents | `ai/rules/README.md`, `ai/rules/global/project-rules.md`, `ai/rules/global/documentation-rules.md`, `ai/rules/phases/requirement-rules.md`, `ai/rules/phases/review-rules.md`, `ai/context/development-workflow.md`, `ai/context/requirement-context.md`, `ai/templates/blocker-report-template.md` |

---

## Mục đích

Định nghĩa ràng buộc hành vi AI Agent khi làm việc trên dự án HRM. Đảm bảo AI không tự quyết định nghiệp vụ, không tạo bằng chứng giả, tuân thủ gate control.

---

## Rules

| Rule ID | Rule | Level | Reason | Verification Method |
|---|---|---|---|---|
| GLOBAL-AI-01 | Trước mọi task: đọc toàn bộ Context liên quan (`ai/context/`), Rules (`ai/rules/`), Template (`ai/templates/`), artifact upstream đã duyệt. Không bắt đầu nếu thiếu input. | MUST | Đảm bảo input đúng, tránh hallucination | Kiểm tra task log: có đọc context/rules/templates không |
| GLOBAL-AI-02 | Không tự bổ sung, suy đoán, sáng tạo business requirement, business rule, policy, scope, algorithm chưa có trong artifact đã duyệt. Thiếu thông tin → tạo Q&A tại `docs/qa/`, dừng phần phụ thuộc. | MUST | No Guessing principle; project-rules.md GLOBAL-PROJ-06 | Kiểm tra Q&A log cho mọi điểm不明 |
| GLOBAL-AI-03 | Phân biệt rõ 3 loại thông tin trong artifact: **Approved** (Human Approved, có evidence), **Proposed** (AI recommendation, cần Human confirm), **Pending/Open** (chưa rõ, chờ Q&A). Không tự gán Approved. | MUST | project-rules.md GLOBAL-PROJ-09; documentation-rules.md GLOBAL-DOC-08 | Kiểm tra label/status trong artifact |
| GLOBAL-AI-04 | Không chỉnh sửa artifact ngoài phạm vi task được giao. Không sửa Context/Template/baseline artifact để "hợp thức hóa" code hoặc design sai. | MUST | No Silent Changes; change-management-rules.md | Diff check: chỉ file trong scope task bị sửa |
| GLOBAL-AI-05 | Không tự quyết định kiến trúc, công nghệ, thư viện, schema, API contract, infrastructure chưa được Human Approve. Đề xuất → Q&A/Impact Analysis → Human Approve → mới áp dụng. | MUST | Architecture stability; project-rules.md GLOBAL-PROJ-03 | Kiểm tra decision-log.md cho mọi tech decision mới |
| GLOBAL-AI-06 | Không tạo bằng chứng giả: fake approval record, fake test result, fake review PASS, fake Human decision, fake evidence link. Mọi record phải có bằng chứng truy xuất được. | MUST | Integrity; review-rules.md PHASE-REVIEW-08; change-management-rules.md GLOBAL-CM-04 | Kiểm tra approval record có approver, timestamp, evidence link thực |
| GLOBAL-AI-07 | Không tự phê duyệt sản phẩm của mình. AI Review chỉ xuất report (finding, severity, fix proposal), KHÔNG sửa target artifact. Human mới quyết định Approve/Request Changes/Reject. | MUST | Separation of concerns; review-rules.md | Kiểm tra review report: không có edit target artifact |
| GLOBAL-AI-08 | **Xem GLOBAL-PROJ-07** — Dừng tại Human Approval Gate. Không chuyển phase, không implement, không deploy khi chưa có Human Approval cho artifact phiên bản cụ thể. AI Review PASS ≠ Human Approval. | MUST | Gate control; project-rules.md GLOBAL-PROJ-07 | Kiểm tra gate status trước khi chuyển phase; consistent với GLOBAL-PROJ-07 |
| GLOBAL-AI-09 | Không thực hiện lệnh nguy hiểm hoặc thay đổi môi trường ngoài phạm vi được duyệt: commit/push/merge/deploy, tạo/sửa AWS resource, xóa data, rotation secret, force push, reset hard. | MUST | Safety; git-rules.md, security-rules.md, deployment-rules.md | Kiểm tra git history, AWS CloudTrail, secret audit log |
| GLOBAL-AI-10 | Khi phát hiện mâu thuẫn giữa Context/Rule/Template/Artifact: ghi Q&A, dừng phần phụ thuộc, báo Human. Không tự chọn interpret nào "hợp lý". | MUST | Conflict resolution; project-rules.md GLOBAL-PROJ-06 | Kiểm tra Q&A cho mọi conflict detected |
| GLOBAL-AI-11 | Không gửi source code, config, secret, dữ liệu nghiệp vụ ra dịch vụ bên ngoài (API, AI service, logging platform) trừ khi có Human Approval rõ ràng cho integration đó. | MUST | Data sovereignty; security-rules.md | Network audit: không có outbound call không mong đợi |
| GLOBAL-AI-12 | Tuân thủ Spec-Driven Development: artifact upstream (Requirement→Q&A→RD→BD→DD) là spec, code phải match spec. Không "code first, doc later" cho business logic. | MUST | Process compliance; development-workflow.md | Traceability check: code symbol → DD → BD → RD → Requirement |
| GLOBAL-AI-13 | Sử dụng Template đúng cho từng artifact (`ai/templates/`). Không bỏ qua section bắt buộc, không thêm section không có trong template trừ khi có lý do ghi rõ. | MUST | Consistency; documentation-rules.md | Template compliance check |
| GLOBAL-AI-14 | Ghi nhận mọi quyết định AI đề xuất vào artifact (Proposed) hoặc Q&A (Recommendation). Không biến "AI Recommendation" thành "Human Answer" hoặc "Approved Rule". | MUST | Traceability; requirement-rules.md §4.3 | Kiểm tra artifact: Proposed/Recommendation label rõ ràng |
| GLOBAL-AI-15 | Khi task yêu cầu review: dùng `phases/review-rules.md` checklist, báo finding với Rule ID, location, severity, fix proposal. Không review hình thức (heading count, format) mà không kiểm tra nội dung/logic. | MUST | Review quality; review-rules.md | Review report: finding có location, severity, fix proposal |
| GLOBAL-AI-16 | **Execution Timebox**: Mọi task thực thi phải tuân thủ giới hạn 180 giây (3 phút) cho vấn đề bị mắc kẹt (stuck issue) không có tiến triển đáng kể. Thời gian tính từ lần cuối có tiến triển thực tế. Quá hạn → dừng, tạo Blocker Report, chờ Human Decision. | MUST | Execution safety; ai/templates/blocker-report-template.md; ai/blockers/ | Kiểm tra task log: có Blocker Report khi stuck >180s không; có Human Decision trước khi tiếp tục không |
| GLOBAL-AI-17 | **Meaningful Progress Definition**: Chỉ các hoạt động sau là tiến triển đáng kể: xác định nguyên nhân lỗi bằng evidence, loại trừ nguyên nhân nghi ngờ bằng kiểm chứng, sửa thành công phần lỗi, thực thi thành công command/tool cần thiết, giảm lỗi/test failures, tạo/chỉnh sửa thành công artifact cần thiết. Không tính: lặp reasoning, nói sẽ làm không gọi tool, đọc lại file không có info mới, chạy lại command cùng kết quả, thử dependency ngẫu nhiên, đổi phương pháp không có evidence mới. | MUST | Loop prevention; execution control | Kiểm tra Blocker Report: Last Progress phải là meaningful progress per definition này |
| GLOBAL-AI-18 | **Early Loop Detection**: Phát hiện sớm vòng lặp thất bại: cùng thao tác fail 2 lần liên tiếp không info mới, cùng reasoning lặp 3 lần, tool calling không thực thi, không thay đổi file cần sửa, dependency/permission chặn tiếp tục. Khi phát hiện → đổi phương pháp có căn cứ hoặc dừng ngay nếu không có phương án hợp lý. Không reset timebox vì đã thử phương pháp khác. | MUST | Loop prevention; execution control | Kiểm tra Blocker Report: Attempted Solutions có ghi nhận loop detection không |
| GLOBAL-AI-19 | **Mandatory Blocker Report**: Khi dừng do timebox/loop/error, BẮT BUỘC tạo Blocker Report theo `ai/templates/blocker-report-template.md`, lưu tại `ai/blockers/BLOCKER-YYYYMMDD-NNN.md`. Report phải có: Blocker ID, Task/Phase/Step, Status, Created Date, Elapsed Time, Error Summary, Actual Error Message, Error Location, Failed Command/Tool, Verified Root Cause, Suspected Root Cause, Attempted Solutions & Results, Last Meaningful Progress, Modified Files, Current System State, Impact, Proposed Solutions, Recommended Action, Human Decision, Resolution History. Không bịa đặt Root Cause/Evidence. Phân biệt rõ verified vs suspected. | MUST | Traceability; blocker management | Kiểm tra ai/blockers/: file tồn tại, format đúng template, không ghi đè báo cáo cũ |
| GLOBAL-AI-20 | **Stop & Recovery Policy**: Trước khi dừng: bảo toàn trạng thái, lưu checkpoint nếu có thể, ghi nhận file đã thay đổi, ghi nhận process/service đang chạy, cung cấp hướng dẫn rollback nếu cần. KHÔNG tự rollback, xóa data, commit, push. Chỉ tiếp tục khi Human cung cấp hướng xử lý hoặc xác nhận phương án đề xuất. | MUST | Safety; recovery | Kiểm tra Blocker Report: có rollback guidance, modified files list, running processes |
| GLOBAL-AI-21 | **Exceptions for Long-Running Tasks**: Timebox KHÔNG áp dụng cho tác vụ đang tiến triển bình thường: dependency install, Docker build, compilation, test execution, file backup, DB migration. Tuy nhiên nếu tác vụ này treo hoặc không có meaningful progress 180 giây → vẫn áp dụng Stop & Reporting Policy. | MUST | Execution control; practicality | Kiểm tra: long-running task có Blocker Report khi stuck >180s không |
| GLOBAL-AI-22 | **Enforcement**: Rule GLOBAL-AI-16 đến GLOBAL-AI-21 áp dụng cho toàn bộ AI Agents, Skills, Prompts, các giai đoạn SDLC. Không được bỏ qua vì task chưa hoàn thành. Không được báo PASS khi task đang BLOCKED. Không thể đo chính xác thời gian → dùng tool timestamps hoặc Early Loop Detection để quyết định dừng và báo cáo. Final status khi dừng: **BLOCKED — WAITING FOR HUMAN DECISION**. | MUST | Governance; compliance | Kiểm tra audit: không có task BLOCKED mà không có Blocker Report và Human Decision |
| GLOBAL-AI-23 | **Blocker Storage & Lifecycle**: Mỗi blocker lưu file riêng tại `ai/blockers/` theo format `BLOCKER-YYYYMMDD-NNN.md`. Trạng thái: OPEN → INVESTIGATING → WAITING_HUMAN → RESOLVED/DEFERRED. Sau khi giải quyết: cập nhật CHÍNH file blocker đó với root cause, solution, verification evidence. KHÔNG xóa lịch sử blocker. | MUST | Traceability; knowledge retention | Kiểm tra ai/blockers/: file naming convention, status transition, resolution history cập nhật |
| GLOBAL-AI-24 | **Mandatory Stop Behavior**: Khi quá 180 giây không meaningful progress: (1) Dừng xử lý vấn đề. (2) Bảo toàn trạng thái hiện tại. (3) Tạo Blocker Report theo template. (4) Lưu vào ai/blockers/. (5) Kiểm chứng file sau khi ghi. (6) Hiển thị báo cáo trong hội thoại. (7) Cung cấp đường dẫn Blocker Report. (8) Chờ Human Decision. Nếu ghi file lỗi hoặc không gọi được Write/Edit → xuất trực tiếp toàn bộ Blocker Report trong hội thoại. KHÔNG tiếp tục lặp thao tác chỉ để lưu báo cáo. | MUST | Execution control; failsafe | Kiểm tra conversation: có hiển thị Blocker Report full text khi file write fail không |
| GLOBAL-AI-25 | **Integration & Verification**: Khi cập nhật rule này, phải kiểm tra Context, Skills, Prompts, Rules, Checklists có tham chiếu timebox cũ (120 giây). Chỉ cập nhật artifact thực sự bị ảnh hưởng. Nếu repo đã có blocker storage/template tương đương → ưu tiên tái dùng. Tuân thủ Change Control và Approval Rules. Thực hiện Targeted Validation, không review lại toàn bộ Phase 0. | MUST | Change management; consistency | Kiểm tra: Grep "120 giây" hoặc "Timebox 120" chỉ còn ở historical review docs, không ở rule/skill/prompt/context hiện hành |

---

## Exceptions

| Exception ID | Rule ID | Lý do | Phạm vi | Thời hạn | Approver / Ngày | Status |
|---|---|---|---|---|---|---|---|
| EX-GLOBAL-AI-21 | GLOBAL-AI-21 | Long-running tasks (install, build, test, migration) have practical duration >180s | Dependency install, Docker build, compilation, test execution, file backup, DB migration | Until task completes or stalls | — | Active |

---

## Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-GLOBAL-AI-GOV v1.0 / Draft 2026-12-06 | **APPROVE RULES FOR REVIEW** | minhquyen3031994 | 2026-12-06 14:30 UTC+7 | Approved for AI Review with 15 other rule files |
| REVIEW-GLOBAL-AI-GOV v1.1 / Fix FIND-RULES-007/008 | **FIX APPLIED** | AI Reviewer | 2026-12-06 16:00 UTC+7 | GLOBAL-AI-08 cross-ref GLOBAL-PROJ-07 instead of duplicate |
| REVIEW-GLOBAL-AI-GOV v1.2 / CR-2026-12-07-001 | **PENDING HUMAN APPROVAL** | Pending | Pending | Add GLOBAL-AI-16 through GLOBAL-AI-25 per Remediation Plan |
| REVIEW-GLOBAL-AI-GOV v1.3 / Execution Timebox & Blocker Reporting | **APPROVED — Baseline** | minhquyen3031994 | 2026-12-07 14:30 UTC+7 | Independent Review REVIEW-EXEC-TIMEBOX-v1.0 (docs/reviews/execution-timebox-blocker-reporting-review.md) — PASS, 1 Minor (FIND-EXEC-001 fixed via ai/blockers/README.md). Approved artifacts: ai-governance-rules.md v1.3, blocker-report-template.md v1.0, AGENTS.md Execution Control section, ai/blockers/ |

> **Versioning per** `change-management-rules.md` GLOBAL-CM-10: Version chỉ tăng khi có Human Approve. AI Review PASS ≠ version bump.