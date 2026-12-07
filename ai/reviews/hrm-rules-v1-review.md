# AI Review — HRM Rules v1

Revision: HRM-RULES-v1. Ngày review: 2026-12-06 (Asia/Tokyo). Reviewer: Codex, tự review trong task tạo rules; không phải human hoặc independent review.

## Đầu vào và phạm vi

Đã đọc toàn bộ sáu file ai/context/. Đối chiếu yêu cầu thiết lập rules của user với AGENTS.md, tám file ai/rules/, Q&A và Impact Analysis đi kèm. Các SHA256 ở cuối định danh chính xác artifact được review; review record này không tự cấp approval.

## Đối chiếu yêu cầu

| Yêu cầu | Nguồn quy tắc | Kết quả |
| --- | --- | --- |
| Đọc context và tài liệu liên quan trước task | AGENTS.md: Trước mọi task | Đạt |
| Không suy đoán requirement | AGENTS.md và project-rules.md | Đạt |
| Phát hiện thiếu và tạo Q&A | sdlc-rules.md: Q&A | Đạt; có Q&A cho Skills/governance |
| Chỉ triển khai từ tài liệu được duyệt | AGENTS.md, coding-rules.md | Đạt; phân biệt soạn draft với triển khai |
| Review và approval mỗi công đoạn | sdlc-rules.md: Gate | Đạt; unit test trong Code không bị chặn |
| Traceability Requirement/RD/BD/DD/Code/Test Case | sdlc-rules.md: Traceability | Đạt; không đòi commit tự động |
| Schema qua Flyway | database-rules.md | Đạt |
| Không hardcode password/token/API key | security-rules.md | Đạt; gồm config, test và docs |
| Không tự đổi kiến trúc/tài liệu approve | sdlc-rules.md: Impact Analysis | Đạt; proposal được duyệt trước sửa baseline |
| Không tự commit/push/merge/deploy | git-rules.md | Đạt; approval tài liệu không phải quyền thực thi |
| Mọi thay đổi có Impact Analysis | sdlc-rules.md; hrm-rules-v1-impact.md | Đạt; có phân tích cho chính task này |
| Không dùng dữ liệu nhân viên thực tế | security-rules.md | Đạt; yêu cầu dữ liệu tổng hợp |
| Tám nhóm rules, ngắn gọn và tái sử dụng | ai/rules/ | Đạt; cơ chế chung tập trung tại SDLC, chuyên đề tham chiếu |
| Điều kiện bắt buộc sử dụng Skills | AGENTS.md: Bắt buộc dùng Skill khi nào | Có cơ chế kích hoạt; ánh xạ từng Skill chờ RULE-Q01 |

## Tính nhất quán và phát hiện

- Không phát hiện mâu thuẫn chặn review với phạm vi/stack/kiến trúc và chuỗi SDLC trong context.
- Không nâng các đề xuất module, database, JWT, AWS, branch convention hoặc coverage thành quyết định nghiệp vụ đã duyệt.
- Core rules trong AGENTS.md là bản tóm tắt; phần cơ chế chi tiết thuộc từng rule, tránh định nghĩa gate/Q&A/traceability lại ở nhiều nơi.
- RULE-Q01: .agents/skills/ chưa tồn tại. Không thể xác minh hoặc ánh xạ từng Skill cụ thể; đã ghi cơ chế discovery/trigger và cách xử lý Skill thiếu. Không tuyên bố đã hoàn tất ánh xạ cụ thể.
- RULE-Q02/RULE-Q03: approver theo công đoạn và quy ước record/ID chưa được xác nhận trong context. Đã giữ trạng thái Pending và chỉ dùng ID draft cục bộ; cần quyết định của chủ dự án trước khi áp dụng các quy ước này như baseline.
- Chưa tạo bản ghi Human Approval, chưa chỉnh context, chưa code nghiệp vụ hoặc triển khai. Trạng thái Git trước task đã có các thư mục khởi tạo untracked; không ghi đè/xóa chúng.

## Kiểm chứng thực tế

- Kiểm tra đủ tám file ai/rules/ và AGENTS.md tại root.
- Script PowerShell kiểm tra 11 file đầu ra trước review: 14 liên kết Markdown nội bộ đều trỏ tới đường dẫn tồn tại; đọc UTF-8 không có ký tự thay thế U+FFFD.
- Đọc đối chiếu nội dung với sáu context và yêu cầu user. Không chạy JUnit/Vitest/Playwright vì đây là thay đổi tài liệu, chưa có ứng dụng hoặc test runner.
- Lệnh Git chỉ đọc status; không commit, push, merge hoặc deploy.

## Kết luận

Sẵn sàng gửi chủ dự án review HRM-RULES-v1, với ba Q&A còn mở nêu rõ ở trên. Human Approval: Pending. Dừng tại đây; không chuyển sang công đoạn hoặc task khác cho đến khi có chỉ thị tiếp theo.

## SHA256 của artifact được review

| Artifact | SHA256 |
| --- | --- |
| AGENTS.md | EE964C8E8861D56FDEFD9E3255225113D8CE776F8958610919EF5CEE8D5958FF |
| ai/rules/coding-rules.md | 61585558488821357F1B3699896A4AF785315E7FD1C8D1753B7DCCD6C3854E16 |
| ai/rules/database-rules.md | 99FFB0F301F94F31BDAEC5D2C8500A2C48B288D13F3F5693BB4B9A0B7F5B4B6F |
| ai/rules/documentation-rules.md | F3BA057AD74D7E627A9BCC6DE574C70C7E5FD5061AFD2B1DF950F0BFE3FCF8C8 |
| ai/rules/git-rules.md | 36967FF4EF84540805F9936F4451493D6BC3A297768E103B4AA9FB174FBD5393 |
| ai/rules/project-rules.md | 9B727F722A76B29434AD77CDDA37532E7ECDF667817495506FCE6FC7121967B7 |
| ai/rules/sdlc-rules.md | 906BAC70464FC53411ED402FF0BC33B47B888E93A83E37AF72E73FEFB4BEC05C |
| ai/rules/security-rules.md | 648055E69E09966DB6B390F794D81FFB83649927294E9EC7516198017582D85D |
| ai/rules/testing-rules.md | F03C5FA2FFA3C33FD3F2359CAEBC83F20A4891EE98BDBB190BC6B8DABFEE6359 |
| docs/qa/ai-rules-questions.md | 080C67D25CAB8B9EA202B840A2CA13FB56B3F51858DD0E13A7B9ECBB08D25AD2 |
| ai/reviews/hrm-rules-v1-impact.md | B8123F64C81DDE12A74DD1F152D6879D67E13643287625A8D20258AFAE358083 |
