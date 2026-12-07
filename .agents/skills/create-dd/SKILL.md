---
name: create-dd
description: "Sử dụng khi tạo hoặc sửa Detailed Design và hợp đồng OpenAPI từ RD, BD đã duyệt, trước khi implement-code."
---

# create-dd

Áp dụng độc lập cho D01–D05 hoặc phạm vi liên domain; không cần chạy Skill tạo artifact trước nếu input đã có và hợp lệ. Khi bắt đầu, đọc AGENTS.md tại root, toàn bộ ai/context/, ai/rules/project-rules.md; đọc các rule chuyên đề theo bảng task trong AGENTS.md. Mọi đường dẫn trong Skill tính từ repository root.

Dùng gate (`ai/quality-gates.md`), Q&A (`ai/rules/requirement-rules.md`), traceability (`ai/rules/documentation-rules.md` GLOBAL-DOC-06, `ai/rules/review-rules.md` PHASE-REVIEW-10) và Impact Analysis (`ai/rules/change-management-rules.md` GLOBAL-CM-10), không định nghĩa policy nghiệp vụ mới. Chỉ dùng dữ liệu tổng hợp, không hardcode secret. Không tự commit, push, merge hoặc deploy. Tự chạy Skill khác không phải điều kiện để Skill này hoạt động; handoff chỉ là đề xuất task tiếp theo, không phải quyền vượt gate.

## 1. Purpose

Tạo thiết kế chi tiết đủ để code và test mà không suy đoán nghiệp vụ.

## 2. Input

RD, BD, ADR đã approve; DD/API hiện có; quyết định stack và schema liên quan.

## 3. Preconditions

RD/BD đúng revision đã qua AI Review/Human Approval; các quyết định thiết kế cần dùng có bằng chứng.

## 4. Execution Steps

1. Map RD/BD ID tới component, operation, màn hình và trách nhiệm domain.
2. Đặc tả request/response/error, validation, quyền/phạm vi dữ liệu, luồng trạng thái, transaction và concurrency theo yêu cầu.
3. Chi tiết schema/constraint/index, ownership và kế hoạch Flyway; mô tả frontend/backend, cấu hình và test seam theo thiết kế đã chọn.
4. Lưu docs/dd/ và docs/api/; kiểm tra DD ↔ OpenAPI ↔ BD/RD, ghi Q&A phần thiếu; chuẩn bị review-dd.

## 5. Output

DD draft, OpenAPI draft và data/migration design liên quan; traceability và Impact Analysis.

## 6. Quality Checklist

Mỗi chi tiết có nguồn hoặc nhãn proposal; không tự chọn TTL JWT, policy, field hay endpoint như đã approve; đủ normal/error/authorization paths.

## 7. Completion Criteria

DD/API đủ để review khả năng triển khai; review-dd và Human Approval trước Code.

## 8. Stop Conditions

Upstream chưa duyệt hoặc thiếu quyết định API/schema/security làm code phải đoán: dừng phần đó và tạo Q&A.

## Templates and Quality Gates

Đọc trước khi thực hiện; links ở mục này tính từ thư mục Skill. Vị trí lưu artifact theo repository root và Output. Không đổi trigger hoặc cấp thêm quyền thực thi.

- Gates: [dd](../../../ai/quality-gates.md#dd). Áp dụng thêm [common](../../../ai/quality-gates.md#common), [decision](../../../ai/quality-gates.md#decision), [approval](../../../ai/quality-gates.md#approval), [failure](../../../ai/quality-gates.md#failure).
- [dd template](../../../ai/templates/dd-template.md)
- [Matrix](../../../ai/templates/traceability-matrix-template.md) và [Impact Analysis](../../../ai/templates/impact-analysis-template.md) khi ghi/cập nhật nội dung tương ứng; chỉ link record hiện có nếu không thay đổi.
