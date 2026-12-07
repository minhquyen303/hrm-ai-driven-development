---
name: analyze-change-request
description: "Sử dụng khi có change request hoặc phát hiện cần thay requirement, thiết kế, code, schema, test hay deployment baseline; tạo Impact Analysis trước khi áp dụng."
---

# analyze-change-request

Áp dụng độc lập cho D01–D05 hoặc phạm vi liên domain; không cần chạy Skill tạo artifact trước nếu input đã có và hợp lệ. Khi bắt đầu, đọc AGENTS.md tại root, toàn bộ ai/context/, ai/rules/project-rules.md; đọc các rule chuyên đề theo bảng task trong AGENTS.md. Mọi đường dẫn trong Skill tính từ repository root.

Dùng gate (`ai/quality-gates.md`), Q&A (`ai/rules/requirement-rules.md`), traceability (`ai/rules/documentation-rules.md` GLOBAL-DOC-06, `ai/rules/review-rules.md` PHASE-REVIEW-10) và Impact Analysis (`ai/rules/change-management-rules.md` GLOBAL-CM-10), không định nghĩa policy nghiệp vụ mới. Chỉ dùng dữ liệu tổng hợp, không hardcode secret. Không tự commit, push, merge hoặc deploy. Tự chạy Skill khác không phải điều kiện để Skill này hoạt động; handoff chỉ là đề xuất task tiếp theo, không phải quyền vượt gate.

## 1. Purpose

Xác định phạm vi và chuỗi artifact cần thay/duyệt lại, không tự áp dụng change.

## 2. Input

Change request có nguồn; baseline/revision và approval hiện có; traceability, phụ thuộc và artifact bị ảnh hưởng.

## 3. Preconditions

Có task phân tích thay đổi; cho phép đầu vào CR chưa đầy đủ để tạo Q&A. Không cần CR được duyệt trước khi phân tích.

## 4. Execution Steps

1. So sánh hiện trạng với thay đổi yêu cầu; chỉ rõ lý do và affected ID, không mở rộng phạm vi.
2. Truy vết Requirement → RD → BD → DD → Code → Test/release theo cả hai chiều; đánh giá business/API/data/security/infra và cross-domain.
3. Đánh giá compatibility, migration, rủi ro, phương án phục hồi và test hồi quy; ghi unknown vào Q&A, không tự kết luận không ảnh hưởng khi chưa kiểm tra.
4. Đề xuất phương án, thứ tự artifact phải mở lại, gate và nhu cầu reapproval; lưu proposal tại docs/requirements/ hoặc ADR proposal nếu kiến trúc.
5. Lưu Impact Analysis tại ai/reviews/, AI review phân tích và xin Human Approval cho change trước khi sửa baseline.

## 5. Output

Change proposal, Impact Analysis, affected-ID matrix, Q&A và kế hoạch reapproval; không có code hoặc baseline bị sửa.

## 6. Quality Checklist

Phân biệt ảnh hưởng có evidence với unknown; đủ domain/data/security/test; không approval giả hoặc thay baseline.

## 7. Completion Criteria

Phân tích đủ để con người quyết định Approve/Request changes/Reject; chỉ thực hiện change sau quyết định rõ ràng.

## 8. Stop Conditions

Không xác định được baseline/nguồn hoặc phụ thuộc: ghi Q&A và dừng khuyến nghị chưa có căn cứ; không sửa artifact thay vì phân tích.

## Templates and Quality Gates

Đọc trước khi thực hiện; links ở mục này tính từ thư mục Skill. Vị trí lưu artifact theo repository root và Output. Không đổi trigger hoặc cấp thêm quyền thực thi.

- Gates: [change](../../../ai/quality-gates.md#change). Áp dụng thêm [common](../../../ai/quality-gates.md#common), [decision](../../../ai/quality-gates.md#decision), [approval](../../../ai/quality-gates.md#approval), [failure](../../../ai/quality-gates.md#failure).
- [change-request template](../../../ai/templates/change-request-template.md)
- [impact-analysis template](../../../ai/templates/impact-analysis-template.md)
- [qa template](../../../ai/templates/qa-template.md)
- [review-report template](../../../ai/templates/review-report-template.md)
- [Matrix](../../../ai/templates/traceability-matrix-template.md) và [Impact Analysis](../../../ai/templates/impact-analysis-template.md) khi ghi/cập nhật nội dung tương ứng; chỉ link record hiện có nếu không thay đổi.
