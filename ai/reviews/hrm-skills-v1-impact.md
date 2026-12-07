# Impact Analysis — SDLC Skills v1

Revision: HRM-SKILLS-v1. Trạng thái: Draft, Pending Human Approval cho đầu ra mới.

- Nguồn: user yêu cầu 15 reusable Skills, tám mục mỗi Skill, review protocol và cập nhật AGENTS.md; không thực thi nghiệp vụ.
- Approval baseline: user gọi bộ AI Rules là đã approve trong yêu cầu hiện tại. Các nhãn Pending trong file cũ là lịch sử chưa được đồng bộ; không tự sửa tám rules hoặc suy approval RD/BD/DD nghiệp vụ. Yêu cầu hiện tại cho phép rõ ràng cập nhật AGENTS.md và tạo Skills; không cần xin lại quyền thay đổi phạm vi đó.
- Baseline: toàn bộ sáu context, tám rules, AGENTS.md và Q&A rules. Chưa có .agents/skills/. SHA256 AGENTS.md trước thay đổi: EE964C8E8861D56FDEFD9E3255225113D8CE776F8958610919EF5CEE8D5958FF.
- Thay đổi dự kiến: thêm 15 SKILL.md và thay mục routing Skills trong AGENTS.md; cập nhật phần trạng thái AGENTS để chỉ rõ nguồn xác nhận mới, không thay core rules. Thêm phân tích và báo cáo kiểm chứng trong ai/reviews/.
- Tác động: quy trình làm việc của Codex và routing theo loại task. RULE-Q01 được giải đáp về danh sách bằng 15 tên do user cung cấp; trigger/mapping mới chờ review đầu ra. Không sửa Q&A cũ; RULE-Q02 và quy ước ID tổng thể vẫn cần xác nhận.
- Không tác động: business requirement, API, data schema, source, CI runtime hoặc AWS; không thực thi Skill trên domain, không commit/push/merge/deploy.
- Rủi ro: review tự sửa artifact, PASS bị hiểu là approval, gate sai thứ tự, deployment design bị hiểu là deploy. Giảm bằng protocol review chỉ xuất report, gate đầu vào rõ, unit test trong Code được phép, deployment chỉ thiết kế và cần evidence Test trước thực thi release.
- Kiểm chứng: chạy quick_validate.py của skill-creator cho từng Skill; kiểm tra tám mục, đường dẫn, mapping đủ 15 tên; review ngữ nghĩa so với Rules/Workflow. Chỉ kiểm tra tĩnh, không chạy nghiệp vụ.
- Duyệt tiếp theo: Human Approval cho Skills và routing mới; không tự gán approval. Có thể sửa draft theo review; không chỉnh context/rules để hợp thức hóa Skills.
