---
name: create-test-case
description: "Sử dụng khi tạo hoặc sửa Test Case từ acceptance criteria và thiết kế đã duyệt; không phải chạy test hoặc suy expected result từ code."
---

# create-test-case

Áp dụng độc lập cho D01–D05 hoặc phạm vi liên domain; không cần chạy Skill tạo artifact trước nếu input đã có và hợp lệ. Khi bắt đầu, đọc AGENTS.md tại root, toàn bộ ai/context/, ai/rules/project-rules.md; đọc các rule chuyên đề theo bảng task trong AGENTS.md. Mọi đường dẫn trong Skill tính từ repository root.

Dùng gate (`ai/quality-gates.md`), Q&A (`ai/rules/requirement-rules.md`), traceability (`ai/rules/documentation-rules.md` GLOBAL-DOC-06, `ai/rules/review-rules.md` PHASE-REVIEW-10) và Impact Analysis (`ai/rules/change-management-rules.md` GLOBAL-CM-10), không định nghĩa policy nghiệp vụ mới. Chỉ dùng dữ liệu tổng hợp, không hardcode secret. Không tự commit, push, merge hoặc deploy. Tự chạy Skill khác không phải điều kiện để Skill này hoạt động; handoff chỉ là đề xuất task tiếp theo, không phải quyền vượt gate.

## 1. Purpose

Tạo Test Case truy vết được để kiểm chứng yêu cầu trong phạm vi Test.

## 2. Input

RD/acceptance criteria, BD/DD/API được duyệt; Code đã duyệt cho công đoạn Test; test case hiện có và Impact Analysis.

## 3. Preconditions

Đầu vào được review/approve cho phạm vi; Code có Human Approval trước khi chuyển công đoạn Test. Unit test trong Code thuộc implement-code, không áp gate này ngược lên unit test.

## 4. Execution Steps

1. Lập coverage Requirement/RD ID → BD/DD → Test Case ID; chỉ ra yêu cầu chưa có case.
2. Viết tiền điều kiện, dữ liệu tổng hợp, bước, expected result, cleanup và mức unit/integration/E2E phù hợp.
3. Bao phủ luồng chính, ngoại lệ/biên, trạng thái và quyền được quy định; database change có migration validation và upgrade path.
4. Lưu test specification tại tests/ trong vị trí phù hợp, dẫn đến code/test automation nếu có; chuẩn bị review-test-case.

## 5. Output

Test Case draft, coverage matrix, dữ liệu tổng hợp và Q&A cho expected result chưa rõ; Impact Analysis.

## 6. Quality Checklist

Expected result độc lập code; repeatable và cô lập; không tự đặt coverage threshold; đủ quyền/phạm vi tài nguyên theo RD.

## 7. Completion Criteria

Test Case sẵn sàng review-test-case; approval case trước execute-test theo kế hoạch Test.

## 8. Stop Conditions

Expected result thiếu nguồn, upstream chưa duyệt hoặc môi trường/dữ liệu chưa xác định: ghi Q&A, không đoán hoặc chạy test.

## Templates and Quality Gates

Đọc trước khi thực hiện; links ở mục này tính từ thư mục Skill. Vị trí lưu artifact theo repository root và Output. Không đổi trigger hoặc cấp thêm quyền thực thi.

- Gates: [test-case](../../../ai/quality-gates.md#test-case). Áp dụng thêm [common](../../../ai/quality-gates.md#common), [decision](../../../ai/quality-gates.md#decision), [approval](../../../ai/quality-gates.md#approval), [failure](../../../ai/quality-gates.md#failure).
- [test-case template](../../../ai/templates/test-case-template.md)
- [Matrix](../../../ai/templates/traceability-matrix-template.md) và [Impact Analysis](../../../ai/templates/impact-analysis-template.md) khi ghi/cập nhật nội dung tương ứng; chỉ link record hiện có nếu không thay đổi.
