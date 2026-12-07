# HRM — Codex Instructions

Áp dụng cho toàn repository. User xác định HRM-RULES-v1 đã approve trong yêu cầu tạo Skills. Routing/Skills HRM-SKILLS-v1 mới đang chờ Human Approval; nhãn Pending trong tám file rules được giữ nguyên như lịch sử, không mở rộng approval sang artifact nghiệp vụ. Chuẩn BD business-first/function-driven mới cũng là proposal chờ Human Approval riêng và không áp dụng hồi tố lên BD hiện có. Không coi việc tạo file này là phê duyệt quy trình hoặc thiết kế nghiệp vụ.

## Trước mọi task

1. Đọc toàn bộ Markdown trong ai/context/ (bao gồm **requirement-context.md** cho Requirement/Q&A/RD), AGENTS.md có phạm vi áp dụng và tài liệu liên quan đến task; kiểm tra trạng thái Git trước khi sửa.
2. Luôn đọc [project-rules](ai/rules/global/project-rules.md) và [ai-governance-rules](ai/rules/global/ai-governance-rules.md), [architecture-rules](ai/rules/global/architecture-rules.md), [security-rules](ai/rules/global/security-rules.md), [git-rules](ai/rules/global/git-rules.md), [change-management-rules](ai/rules/global/change-management-rules.md), [database-rules](ai/rules/global/database-rules.md), [documentation-rules](ai/rules/global/documentation-rules.md). Đọc thêm phase-specific rules phù hợp trong bảng dưới; task nhiều loại phải đọc hợp của các rule.
3. Xác định công đoạn, phạm vi, phiên bản đầu vào và bằng chứng phê duyệt. Chỉ triển khai dựa trên tài liệu đã được duyệt; không coi yêu cầu tạo draft là duyệt nội dung draft.
4. Kiểm tra Skills theo mục bên dưới trước khi thực hiện công việc tương ứng.
5. Với task Requirement/Q&A/RD: bắt buộc đọc [requirement-rules](ai/rules/phases/requirement-rules.md), [requirement-context](ai/context/requirement-context.md), template và [checklist](ai/checklists/requirement-review-checklist.md) mới.

## Quy tắc cốt lõi bắt buộc

- Không suy đoán business requirement. Ghi điểm thiếu/mâu thuẫn thành Q&A tại docs/qa/ và dừng phần phụ thuộc câu trả lời; vẫn có thể làm phần độc lập được cho phép.
- Tuân thủ Requirement → Q&A → RD → BD → DD → Code → Test → Deployment. Mỗi công đoạn phải có AI Review và Human Approval trước khi chuyển bước; không tự ghi Approve.
- Giữ traceability Requirement ↔ RD ↔ BD ↔ DD ↔ Code ↔ Test Case; liên kết thêm Q&A và release khi liên quan.
- Mọi thay đổi phải có Impact Analysis. Không tự ý sửa kiến trúc hoặc tài liệu đã approve; đề xuất thay đổi, review và xin duyệt trước khi áp dụng vào baseline.
- Mọi thay đổi schema phải qua Flyway. Không hardcode password, token hoặc API key. Không dùng dữ liệu nhân viên thực tế.
- Không tự ý commit, push, merge hoặc deploy; cần chỉ thị rõ ràng cho hành động và phạm vi cụ thể. Approval artifact không tự cấp quyền thực hiện các hành động này.
- Khi hướng dẫn mâu thuẫn, tuân thủ thứ bậc instruction của môi trường Codex; báo mâu thuẫn và tạo Q&A cho quyết định dự án chưa rõ. Rule/Skill cục bộ không được nới lỏng các gate nếu chưa được chủ dự án cho phép rõ ràng.

## Execution Control (Global AI Governance)

**Tuân thủ GLOBAL-AI-16 đến GLOBAL-AI-25** trong `ai/rules/global/ai-governance-rules.md` — **Execution Control** bao gồm:
- **Timebox 180 giây (3 phút)** cho vấn đề bị mắc kẹt (stuck issue) không có tiến triển đáng kể
- **Meaningful Progress**: chỉ tính xác định nguyên nhân bằng evidence, loại trừ nguyên nhân nghi ngờ, sửa thành công phần lỗi, thực thi thành công command/tool, giảm lỗi/test failures, tạo/chỉnh sửa artifact cần thiết
- **Early Loop Detection**: cùng thao tác fail 2 lần, cùng reasoning lặp 3 lần, tool không thực thi, không thay đổi file, dependency/permission chặn → đổi phương pháp hoặc dừng
- **Mandatory Blocker Report**: theo `ai/templates/blocker-report-template.md`, lưu tại `ai/blockers/BLOCKER-YYYYMMDD-NNN.md`
- **Stop & Recovery Policy**: bảo toàn trạng thái, checkpoint, rollback guidance, KHÔNG tự rollback/commit/push
- **Exceptions**: dependency install, Docker build, compilation, test execution, file backup, DB migration (nhưng vẫn áp dụng nếu treo >180s)
- **Enforcement**: áp dụng toàn bộ AI Agents, Skills, Prompts, SDLC phases. Final status khi dừng: **BLOCKED — WAITING FOR HUMAN DECISION**

> Không sao chép toàn bộ rule vào đây. Luôn đọc `ai-governance-rules.md` để có full rule text.

## Đọc rule theo task

| Task | Rule chi tiết bắt buộc ngoài hai rule luôn đọc |
| --- | --- |
| Phân tích yêu cầu, tạo Q&A, tạo/sửa/review Requirement | [requirement-rules](ai/rules/phases/requirement-rules.md), [documentation-rules](ai/rules/global/documentation-rules.md); áp dụng [requirement checklist](ai/checklists/requirement-review-checklist.md) và [requirement gate](ai/quality-gates.md#requirement), [qa gate](ai/quality-gates.md#qa) |
| Tạo/sửa/review RD | [requirement-rules](ai/rules/phases/requirement-rules.md), [documentation-rules](ai/rules/global/documentation-rules.md); áp dụng [requirement checklist](ai/checklists/requirement-review-checklist.md) và [rd gate](ai/quality-gates.md#rd) |
| Tạo/sửa/review Basic Design | [documentation-rules](ai/rules/global/documentation-rules.md), [bd-rules](ai/rules/phases/bd-rules.md); áp dụng [BD checklist](ai/checklists/bd-review-checklist.md) và [BD gate](ai/quality-gates.md#bd) |
| Scaffold, viết/sửa/refactor source, dependency hoặc build | [coding-rules](ai/rules/phases/coding-rules.md), [testing-rules](ai/rules/phases/testing-rules.md), [security-rules](ai/rules/global/security-rules.md) |
| Model dữ liệu, schema, SQL, persistence, migration, seed | [database-rules](ai/rules/global/database-rules.md), [security-rules](ai/rules/global/security-rules.md), [testing-rules](ai/rules/phases/testing-rules.md) |
| Authentication, authorization, JWT, secrets, dữ liệu, cấu hình runtime/hạ tầng | [security-rules](ai/rules/global/security-rules.md); thêm [database-rules](ai/rules/global/database-rules.md) nếu chạm database |
| Test plan, test case, automation, chạy hoặc review test | [testing-rules](ai/rules/phases/testing-rules.md), [security-rules](ai/rules/global/security-rules.md) |
| Thay đổi worktree, thao tác Git/GitHub, CI/CD, release/deployment | [git-rules](ai/rules/global/git-rules.md); thêm [security-rules](ai/rules/global/security-rules.md) cho CI/CD/deployment và [database-rules](ai/rules/global/database-rules.md) nếu có migration |

## Bắt buộc dùng Skill khi nào

Nguồn Skills: .agents/skills/<skill-name>/SKILL.md. Trước task, kiểm tra tên/description hiện có; đọc đầy đủ mọi Skill được gọi đích danh hoặc có trigger phù hợp. Bảng dưới là ánh xạ bắt buộc cho 15 Skills, không tự mở rộng task hoặc chạy cả chuỗi SDLC.

| Skill | Khi bắt buộc sử dụng |
| --- | --- |
| [analyze-requirement](.agents/skills/analyze-requirement/SKILL.md) | Phân tích yêu cầu đầu vào, làm rõ phạm vi hoặc tạo Q&A Requirement |
| [create-rd](.agents/skills/create-rd/SKILL.md) | Tạo/sửa draft RD từ Requirement và Q&A đã duyệt |
| [review-rd](.agents/skills/review-rd/SKILL.md) | Review/re-review RD trước BD |
| [create-bd](.agents/skills/create-bd/SKILL.md) | Tạo/sửa draft BD từ RD đã duyệt theo Basic Design Rules/Context/Template/Gate mới sau khi chuẩn được Human Approval |
| [review-bd](.agents/skills/review-bd/SKILL.md) | Review/re-review BD trước DD; áp dụng checklist function-driven sau khi chuẩn được Human Approval |
| [create-dd](.agents/skills/create-dd/SKILL.md) | Tạo/sửa DD hoặc hợp đồng OpenAPI từ RD/BD đã duyệt |
| [review-dd](.agents/skills/review-dd/SKILL.md) | Review/re-review DD/OpenAPI trước Code |
| [implement-code](.agents/skills/implement-code/SKILL.md) | Scaffold, viết/sửa/refactor source, dependency/build hoặc migration theo thiết kế đã duyệt |
| [review-code](.agents/skills/review-code/SKILL.md) | Review/re-review code và migration/test liên quan trước Test |
| [create-test-case](.agents/skills/create-test-case/SKILL.md) | Tạo/sửa Test Case trong công đoạn Test từ yêu cầu và thiết kế đã duyệt |
| [review-test-case](.agents/skills/review-test-case/SKILL.md) | Review/re-review Test Case/coverage trước thực thi |
| [execute-test](.agents/skills/execute-test/SKILL.md) | Thực thi kế hoạch/case/suite đã duyệt trong công đoạn Test; unit test trong Code vẫn theo implement-code |
| [analyze-change-request](.agents/skills/analyze-change-request/SKILL.md) | Có CR hoặc phát hiện cần thay requirement/thiết kế/code/schema/test/deployment baseline; phân tích trước sửa |
| [create-deployment-design](.agents/skills/create-deployment-design/SKILL.md) | Tạo/sửa thiết kế AWS/CI/CD/runbook; chỉ thiết kế, không tạo tài nguyên/deploy |
| [review-deployment-design](.agents/skills/review-deployment-design/SKILL.md) | Review/re-review deployment design và readiness; không thực thi release |

- Nhiều trigger phù hợp: thực hiện phần được giao theo thứ tự phụ thuộc, analyze-change-request trước thay baseline; không tự nối create → review → next stage khi chưa có task/gate phù hợp.
- Mỗi Skill dùng độc lập với input hợp lệ, không bắt buộc được tạo bởi Skill khác. Skill tạo draft không được tự duyệt; Review Skill chỉ xuất report, không sửa target. PASS không phải Human Approval.
- Requirement/Q&A và kết quả Test vẫn phải có AI Review/Human Approval theo sdlc-rules.md; analyze-requirement và execute-test mô tả review đầu ra của chính công đoạn. Không thêm công đoạn SDLC mới do tên Skill.
- Có thể chuẩn bị deployment design từ upstream thiết kế đã duyệt; chưa được chuyển gate Deployment hoặc release trước Code/Test approval. Việc thiết kế không cấp quyền commit/push/merge/deploy.
- Skill bắt buộc bị thiếu/không đọc được hoặc hướng dẫn mâu thuẫn: ghi Q&A và dừng phần phụ thuộc. Task không thuộc trigger nào thì theo rules, không ép dùng Skill không liên quan.
- Khi thêm/sửa Skill hoặc routing, thực hiện Impact Analysis, review và xin Human Approval. Không tự cài hoặc tạo Skill ngoài phạm vi task. Thông báo Skill sử dụng; không tạo evidence giả.

## Kết thúc task

Báo cáo file thay đổi, đầu vào và traceability, kết quả kiểm tra thực tế, vấn đề còn mở và trạng thái Human Approval. Sau task tạo/cập nhật rules hoặc Skills, hoàn thành AI Review rồi dừng chờ chủ dự án duyệt trước khi tiếp tục công đoạn khác.
