# HRM — Claude Code Standard V1.0 — CORE (Phase S1)

| Metadata | Giá trị |
| --- | --- |
| Document ID | CC-CORE-S1 |
| Version | 1.0 |
| Status | APPROVED |
| Handoff | READY FOR MERGE |
| Source | Yêu cầu Phase S1 của user ngày 2026-12-09 Asia/Tokyo |
| Related Documents | [AGENTS.md](AGENTS.md), [CR](docs/cr/claude-code-standard-s1.md), [Impact Analysis](ai/reviews/claude-code-standard-s1-impact-analysis.md), [Validation](ai/reviews/claude-code-standard-s1-validation.md) |
| Domain / Owner | HRM, Claude Code CORE / Project Owner; creator: Codex |

## Phạm vi và áp dụng

Quy tắc CORE cơ bản cho Claude Code trong repository HRM, V1.0 — APPROVED sau Independent Review PASS và Human Approval ngày 2026-12-09 Asia/Tokyo. Giữ nguyên baseline Phase 0 và Phase 0.5A; không tạo Shared Standard hoặc Phase-specific Standard trong S1.

Tuân thủ instruction hierarchy của môi trường, yêu cầu user và [AGENTS.md](AGENTS.md). CORE tham chiếu các rule hiện có, không thay thế rule nguồn hoặc mở rộng quyền. Nếu gặp mâu thuẫn dự án chưa rõ: ghi Q&A tại docs/qa/, dừng phần phụ thuộc và báo Human theo GLOBAL-AI-10. Giữ nguyên trạng thái approval riêng của từng artifact.

## Quy tắc CORE

Tất cả CC-01–CC-08 là MUST trong V1.0 đã được duyệt; các rule nguồn đã có hiệu lực vẫn được tuân thủ theo trạng thái approval của chúng.

| ID | Nhóm | Quy tắc | Tận dụng nguồn hiện có |
| --- | --- | --- | --- |
| CC-01 | Execution | Khi đủ thông tin, dùng Tool để thực thi công việc được phép; không lặp lại suy luận/kế hoạch. Chỉ báo hoàn thành phần đã thực thi và kiểm tra thực tế; chưa thực thi phải ghi rõ. | [AI Governance](ai/rules/global/ai-governance-rules.md): GLOBAL-AI-06,17; [Project](ai/rules/global/project-rules.md): GLOBAL-PROJ-12 |
| CC-02 | Scope | Chỉ làm phạm vi được giao; chọn cách đơn giản đủ dùng, không overengineering. Không làm lại công việc đã PASS nếu không có thay đổi liên quan; nếu có thay đổi, kiểm tra lại phần bị ảnh hưởng và dependency theo Impact Analysis. | [Project](ai/rules/global/project-rules.md): GLOBAL-PROJ-05,06; [AI Governance](ai/rules/global/ai-governance-rules.md): GLOBAL-AI-04,25; [Change Management](ai/rules/global/change-management-rules.md): GLOBAL-CM-07,11 |
| CC-03 | Context | Kiểm tra đúng repository, branch và môi trường trước thao tác. Dùng đúng tài liệu/phiên bản APPROVED với evidence cho công việc cần approved input; draft được yêu cầu tạo/review phải ghi rõ Proposed/Pending. Chỉ đọc context cần thiết, nhưng phải đọc đủ toàn bộ context/rule bắt buộc theo AGENTS.md; không đọc thêm hoặc đọc lại tài liệu không liên quan khi không có thông tin mới. | [AGENTS](AGENTS.md): Trước mọi task; [AI Governance](ai/rules/global/ai-governance-rules.md): GLOBAL-AI-01,03,17; [Git](ai/rules/global/git-rules.md): GLOBAL-GIT-01 |
| CC-04 | Error Handling | Phân tích lỗi bằng evidence trước retry; không lặp phương pháp đã thất bại. Tối đa 2 lần retry sau lần thực thi đầu cho cùng lỗi; chỉ retry khi có điều chỉnh có căn cứ. Nếu vẫn lỗi, dừng và báo cáo. Sau timeout, kiểm tra trạng thái thực tế (process, output, artifact hoặc trạng thái đích) trước khi thực thi lại để tránh tác động trùng. | [AI Governance](ai/rules/global/ai-governance-rules.md): GLOBAL-AI-16–24; áp dụng dừng sớm như bên dưới |
| CC-05 | Command & Tool | Dùng đúng cú pháp shell/OS/tool đang thực thi; kiểm tra cú pháp script bằng parser/check phù hợp trước khi chạy. Ưu tiên command đã được kiểm chứng trong repository/evidence cùng môi trường; kiểm tra lại target và tham số cho task hiện tại. Ưu tiên file-based JSON khi quoting phức tạp; không tạo script phức tạp không cần thiết. Thiếu công cụ kiểm tra cú pháp thì ghi UNVERIFIED và báo giới hạn trước bước phụ thuộc. | [Project](ai/rules/global/project-rules.md): GLOBAL-PROJ-05; [Git](ai/rules/global/git-rules.md): GLOBAL-GIT-01; bổ sung thao tác CORE theo yêu cầu S1 |
| CC-06 | Verification | Chỉ báo PASS khi có evidence truy xuất được: command/tool, môi trường, revision, kết quả/exit code hoặc vị trí nội dung được review. Phân biệt kiểm thử thực tế với review cấu hình/tài liệu; review cấu hình không chứng minh runtime PASS. Không hardcode hoặc bịa kết quả kiểm thử; ghi UNVERIFIED cho phần chưa kiểm chứng. | [AI Governance](ai/rules/global/ai-governance-rules.md): GLOBAL-AI-06,22; [Review](ai/rules/phases/review-rules.md): PHASE-REVIEW-11,14 |
| CC-07 | Safety & Approval | Không tiết lộ Secret trong output, log hoặc tài liệu. Không vượt quyền hay cơ chế bảo vệ; dùng approval flow chính thức khi cần quyền. Không thực hiện thao tác nguy hiểm ngoài phạm vi cho phép. Tuân thủ Human Approval Gate; AI Review PASS không phải Human Approval. Commit/push/merge/deploy cần chỉ thị rõ hành động và phạm vi. | [Security](ai/rules/global/security-rules.md): GLOBAL-SEC-01,02; [AI Governance](ai/rules/global/ai-governance-rules.md): GLOBAL-AI-08,09; [Git](ai/rules/global/git-rules.md): GLOBAL-GIT-02,03 |
| CC-08 | Reporting | Báo cáo ngắn gọn bằng bảng: kết quả, evidence, lỗi, file thay đổi và bước tiếp theo; ghi trạng thái Human Approval. Tách MUST FIX (bắt buộc sửa/chặn gate theo rule) và NICE TO HAVE (cải thiện tùy chọn); không hạ severity để vượt gate. Không có lỗi thì ghi không phát hiện trong phạm vi đã kiểm tra. | [Project](ai/rules/global/project-rules.md): GLOBAL-PROJ-12; [Review](ai/rules/phases/review-rules.md): PHASE-REVIEW-03–05 |

## Dừng lỗi và báo cáo

CC-04 là giới hạn tối đa, không cấp quyền retry đủ hai lần. GLOBAL-AI-18 yêu cầu đổi phương pháp có căn cứ hoặc dừng ngay khi cùng thao tác fail hai lần liên tiếp không có thông tin mới. Giới hạn 180 giây không có meaningful progress và các điều kiện dừng khác của GLOBAL-AI-16–24 vẫn áp dụng; đổi phương pháp không reset timebox.

Khi phải dừng do lỗi/loop/timebox, dùng [Blocker Report](ai/templates/blocker-report-template.md) và lưu tại ai/blockers/ theo GLOBAL-AI-19–24, bảo toàn trạng thái, không tự rollback. Trạng thái khi bị chặn là **BLOCKED — WAITING FOR HUMAN DECISION**; bảng ngắn không thay thế báo cáo blocker bắt buộc.

| Hạng mục báo cáo | Nội dung cần ghi |
| --- | --- |
| Kết quả / Evidence | PASS, FAIL, UNVERIFIED hoặc BLOCKED kèm bằng chứng và phạm vi |
| Lỗi / Mức xử lý | MUST FIX hoặc NICE TO HAVE; nguyên nhân đã xác minh và điều còn nghi ngờ |
| File thay đổi | Đường dẫn và mục đích |
| Bước tiếp theo / Approval | Hành động cần thiết, gate và approval còn Pending |

## Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
| --- | --- | --- | --- | --- |
| Pending independent review / CC-CORE-S1 0.1 | Pending | Pending | Pending | [Creator validation](ai/reviews/claude-code-standard-s1-validation.md); chưa phải independent review hoặc approval |

## S1 Closure - V1.0

| Record | Evidence / Decision |
| --- | --- |
| Independent Review | PASS; no MUST FIX. Source: Independent Review response in this conversation immediately before the user approval dated 2026-12-09 Asia/Tokyo. This records the existing review, not a new review. |
| Reviewed target | CC-CORE-S1 0.1; SHA-256 AFB81C78DC2CADF68613A3AD47647BF754FC07A3F43AFEE6ABE818BA3719D2D5. All eight groups covered; 38 local link occurrences valid; tracked baseline unchanged at review. |
| Human Decision | APPROVE CLAUDE CODE STANDARD V1.0 |
| Approver | Project Owner - user who sent the approval message in this conversation |
| Approval date / timezone | 2026-12-09 Asia/Tokyo; exact message time unavailable |
| Recorded at | 2026-12-09 20:31 Asia/Tokyo; recording time, not approval message time |
| Scope | CC-CORE-S1 V1.0; status updates to CR-CC-S1, IA-CC-S1 and VAL-CC-S1. Reviewed CC-01 through CC-08 content preserved. |
| Approval evidence | User message beginning APPROVE CLAUDE CODE STANDARD V1.0, explicitly requesting approved status, supporting document updates, S1 closure and READY FOR MERGE |
| Accepted limitation | Actual Claude Code behavior remains UNVERIFIED; the user accepts verification and improvement during development. No MUST FIX or accepted Minor findings from the recorded review. |
| Traceability | User S1 request -> CR-CC-S1 -> IA-CC-S1 -> CC-CORE-S1 V1.0 -> VAL-CC-S1 -> Independent Review PASS in this conversation -> Human Approval above |
| Closure | Phase S1 CLOSED - READY FOR MERGE. No commit, push, merge or deployment performed. |

Earlier draft 0.1, Pending statements and pre-approval hashes are historical creation/validation evidence; this closure record defines the current state. No new rules or Phase 0/0.5A changes. Baseline decision-log/context remain unchanged under the user's explicit scope restriction.
