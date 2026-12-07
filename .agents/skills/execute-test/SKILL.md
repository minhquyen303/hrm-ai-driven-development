---
name: execute-test
description: "Sử dụng khi thực thi Test Case hoặc test suite đã duyệt trong công đoạn Test và thu thập bằng chứng; unit test khi code vẫn theo implement-code."
---

# execute-test

Áp dụng độc lập cho D01–D05 hoặc phạm vi liên domain; không cần chạy Skill tạo artifact trước nếu input đã có và hợp lệ. Khi bắt đầu, đọc AGENTS.md tại root, toàn bộ ai/context/, ai/rules/project-rules.md; đọc các rule chuyên đề theo bảng task trong AGENTS.md. Mọi đường dẫn trong Skill tính từ repository root.

Dùng gate (`ai/quality-gates.md`), Q&A (`ai/rules/requirement-rules.md`), traceability (`ai/rules/documentation-rules.md` GLOBAL-DOC-06, `ai/rules/review-rules.md` PHASE-REVIEW-10) và Impact Analysis (`ai/rules/change-management-rules.md` GLOBAL-CM-10), không định nghĩa policy nghiệp vụ mới. Chỉ dùng dữ liệu tổng hợp, không hardcode secret. Không tự commit, push, merge hoặc deploy. Tự chạy Skill khác không phải điều kiện để Skill này hoạt động; handoff chỉ là đề xuất task tiếp theo, không phải quyền vượt gate.

## 1. Purpose

Thực thi kiểm thử có kiểm soát và báo kết quả thực tế, không cấp quyền release.

## 2. Input

Code/build revision đã duyệt; Test Case/kế hoạch đã review và approve; environment, commands, fixtures và phạm vi chạy được cho phép.

## 3. Preconditions

Gate Code → Test và approval case/plan đã đạt; môi trường cô lập có dữ liệu tổng hợp; quyền chạy lệnh và tác dụng phụ đã rõ.

## 4. Execution Steps

1. Xác nhận build, dependency, env và synthetic fixture; không in secret. Kiểm tra lệnh trước khi chạy.
2. Chạy tập test liên quan bằng JUnit/Vitest/Playwright theo cấu hình thật; mở rộng theo Impact Analysis.
3. Ghi từng case PASS/FAIL/BLOCKED/NOT RUN, command, revision, thời điểm/múi giờ, actual result, log đã che dữ liệu và exit code.
4. Phân tích lỗi sản phẩm so với lỗi môi trường; tạo defect gắn affected ID; không sửa code, expected result hay skip để pass trong task chạy test.
5. Tổng hợp coverage, phần chưa chạy và rủi ro; AI review kết quả so với case/upstream, xin Human Approval trước Deployment.

## 5. Output

Test execution report tại tests/, bằng chứng/defect và traceability case → build/code → result; AI Review tại ai/reviews/.

## 6. Quality Checklist

Không tuyên bố pass khi chưa chạy; retry có lý do và giữ lịch sử lần lỗi; không dùng dữ liệu thật; không reset database dùng chung.

## 7. Completion Criteria

Đã ghi đầy đủ kết quả và review report; nếu còn case bắt buộc fail/blocked/not run thì chưa sẵn sàng chuyển Deployment; chờ Human Approval.

## 8. Stop Conditions

Thiếu approval, lệnh không tồn tại, môi trường không an toàn, secret/dữ liệu thật hoặc nguy cơ phá dữ liệu: dừng, ghi BLOCKED và evidence; không tự cài tool ngoài phạm vi.

## Templates and Quality Gates

Đọc trước khi thực hiện; links ở mục này tính từ thư mục Skill. Vị trí lưu artifact theo repository root và Output. Không đổi trigger hoặc cấp thêm quyền thực thi.

- Gates: [test](../../../ai/quality-gates.md#test), [test-case](../../../ai/quality-gates.md#test-case). Áp dụng thêm [common](../../../ai/quality-gates.md#common), [decision](../../../ai/quality-gates.md#decision), [approval](../../../ai/quality-gates.md#approval), [failure](../../../ai/quality-gates.md#failure).
- [test-case template](../../../ai/templates/test-case-template.md)
- [review-report template](../../../ai/templates/review-report-template.md)
- [Matrix](../../../ai/templates/traceability-matrix-template.md) và [Impact Analysis](../../../ai/templates/impact-analysis-template.md) khi ghi/cập nhật nội dung tương ứng; chỉ link record hiện có nếu không thay đổi.
- Dùng execution record trong test-case template để ghi run; review-report template để review kết quả, không tạo mẫu report khác ngoài danh sách.
