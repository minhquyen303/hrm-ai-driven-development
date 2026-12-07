---
name: implement-code
description: "Sử dụng khi scaffold, viết, sửa hoặc refactor source, build hay migration theo thiết kế đã duyệt; không dùng để tự thiết kế nghiệp vụ."
---

# implement-code

Áp dụng độc lập cho D01–D05 hoặc phạm vi liên domain; không cần chạy Skill tạo artifact trước nếu input đã có và hợp lệ. Khi bắt đầu, đọc AGENTS.md tại root, toàn bộ ai/context/, ai/rules/project-rules.md; đọc các rule chuyên đề theo bảng task trong AGENTS.md. Mọi đường dẫn trong Skill tính từ repository root.

Dùng gate (`ai/quality-gates.md`), Q&A (`ai/rules/requirement-rules.md`), traceability (`ai/rules/documentation-rules.md` GLOBAL-DOC-06, `ai/rules/review-rules.md` PHASE-REVIEW-10) và Impact Analysis (`ai/rules/change-management-rules.md` GLOBAL-CM-10), không định nghĩa policy nghiệp vụ mới. Chỉ dùng dữ liệu tổng hợp, không hardcode secret. Không tự commit, push, merge hoặc deploy. Tự chạy Skill khác không phải điều kiện để Skill này hoạt động; handoff chỉ là đề xuất task tiếp theo, không phải quyền vượt gate.

## 1. Purpose

Triển khai đúng DD/OpenAPI đã duyệt trong phạm vi được giao.

## 2. Input

RD/BD/DD, OpenAPI và ADR được duyệt; task code; code hiện có; test criteria và Impact Analysis.

## 3. Preconditions

Có approval đúng revision cho thiết kế áp dụng, gồm cấu hình scaffold/dependency nếu cần; baseline change đã được duyệt khi có.

## 4. Execution Steps

1. Kiểm tra worktree, xác định file/symbol và map DD ID trước khi sửa; bảo toàn thay đổi có sẵn.
2. Triển khai thay đổi nhỏ theo React/TypeScript/Vite hoặc Java 21/Spring Boot/Maven trong domain được duyệt.
3. Dùng Flyway cho schema; giữ secret ngoài code, chỉ dữ liệu tổng hợp; không sửa migration đã áp dụng.
4. Viết/chạy unit test và build/lint/type check phù hợp khi có cấu hình; không cần đợi công đoạn Test để chạy unit test.
5. Ghi DD ↔ file/symbol ↔ test và kết quả thực tế; chuẩn bị review-code. Không commit/push/merge/deploy.

## 5. Output

Thay đổi code/migration được giao, test liên quan, traceability và evidence kiểm tra; báo cáo phần chưa làm.

## 6. Quality Checklist

Đúng thiết kế và domain; không refactor ngoài phạm vi; không policy suy đoán; không secret/dữ liệu thật; test không hợp thức hóa lỗi.

## 7. Completion Criteria

Code sẵn sàng cho review-code; chỉ chuyển Test sau AI Review/Human Approval Code.

## 8. Stop Conditions

Thiếu approval, thiết kế không đủ hoặc cần thay baseline: ghi Q&A/change request, dừng phần ảnh hưởng; không tự sửa thiết kế để khớp code.

## Templates and Quality Gates

Đọc trước khi thực hiện; links ở mục này tính từ thư mục Skill. Vị trí lưu artifact theo repository root và Output. Không đổi trigger hoặc cấp thêm quyền thực thi.

- Gates: [code](../../../ai/quality-gates.md#code). Áp dụng thêm [common](../../../ai/quality-gates.md#common), [decision](../../../ai/quality-gates.md#decision), [approval](../../../ai/quality-gates.md#approval), [failure](../../../ai/quality-gates.md#failure).
- [dd template](../../../ai/templates/dd-template.md)
- [test-case template](../../../ai/templates/test-case-template.md)
- [Matrix](../../../ai/templates/traceability-matrix-template.md) và [Impact Analysis](../../../ai/templates/impact-analysis-template.md) khi ghi/cập nhật nội dung tương ứng; chỉ link record hiện có nếu không thay đổi.
