# Impact Analysis — HRM Rules v1

Revision: HRM-RULES-v1. Trạng thái: Draft, Pending Human Approval.

- Nguồn: user yêu cầu tạo AGENTS.md, tám rule chi tiết, hướng dẫn Skills và AI Review trước khi dừng chờ duyệt.
- Baseline: sáu tài liệu ai/context/; repository chưa có AGENTS.md, ai/rules/ hoặc .agents/skills/. Context chưa được coi là RD/BD/DD nghiệp vụ đã approve.
- Thay đổi: thêm AGENTS.md, tám file ai/rules/, Q&A, phân tích này và AI Review. Không chỉnh nội dung context hoặc baseline đã duyệt.
- Tác động: hướng dẫn Codex trên toàn repository; phân loại rule, gate, evidence và traceability. Không thay đổi requirement nghiệp vụ, API, schema, source, dependency hoặc AWS/CI runtime.
- Security: bổ sung hướng dẫn secret và dữ liệu tổng hợp; không đọc hoặc tạo credential, không sử dụng dữ liệu nhân viên.
- Rủi ro: quy tắc quá rộng có thể gây dừng không cần thiết; phân biệt draft với baseline, chặn phần phụ thuộc, cho phép công việc độc lập. Không có Skill dự án nên ánh xạ cụ thể chưa thể hoàn tất; ghi RULE-Q01.
- Phương án kiểm chứng: đối chiếu đủ 12 yêu cầu bắt buộc, tám nhóm rules, sáu context, đường dẫn liên kết và trạng thái Pending; kiểm tra không thay context, không có file nghiệp vụ/hạ tầng mới.
- Duyệt cần có: chủ dự án review HRM-RULES-v1, giải quyết Q&A tương ứng; chưa chuyển sang triển khai nghiệp vụ hoặc thao tác Git/release.
- Phục hồi nếu cần: đề xuất sửa hoặc loại bỏ các file mới trong phạm vi này sau khi có chỉ thị; không tự xóa baseline hoặc thay đổi của user.
