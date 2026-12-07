---
name: create-deployment-design
description: "Sử dụng khi tạo hoặc sửa thiết kế triển khai AWS, CI/CD và runbook từ thiết kế đã duyệt; chỉ tạo tài liệu, không deploy hay tạo tài nguyên."
---

# create-deployment-design

Áp dụng độc lập cho D01–D05 hoặc phạm vi liên domain; không cần chạy Skill tạo artifact trước nếu input đã có và hợp lệ. Khi bắt đầu, đọc AGENTS.md tại root, toàn bộ ai/context/, ai/rules/project-rules.md; đọc các rule chuyên đề theo bảng task trong AGENTS.md. Mọi đường dẫn trong Skill tính từ repository root.

Dùng gate (`ai/quality-gates.md`), Q&A (`ai/rules/requirement-rules.md`), traceability (`ai/rules/documentation-rules.md` GLOBAL-DOC-06, `ai/rules/review-rules.md` PHASE-REVIEW-10) và Impact Analysis (`ai/rules/change-management-rules.md` GLOBAL-CM-10), không định nghĩa policy nghiệp vụ mới. Chỉ dùng dữ liệu tổng hợp, không hardcode secret. Không tự commit, push, merge hoặc deploy. Tự chạy Skill khác không phải điều kiện để Skill này hoạt động; handoff chỉ là đề xuất task tiếp theo, không phải quyền vượt gate.

## 1. Purpose

Thiết kế deployment/release có gate, kiểm chứng và phục hồi.

## 2. Input

RD/NFR, BD/DD/ADR đã approve; stack AWS; quyết định môi trường; build/test report nếu đã có.

## 3. Preconditions

Upstream thiết kế liên quan đã duyệt và task thiết kế được giao. Có thể chuẩn bị thiết kế trước Test approval, nhưng không chuyển gate Deployment hoặc thực thi release trước Code/Test được duyệt.

## 4. Execution Steps

1. Map yêu cầu/NFR và component tới môi trường, artifact và target AWS; phần region/account/network chưa rõ tạo Q&A.
2. Thiết kế S3/CloudFront, ECR, ECS Fargate, RDS PostgreSQL, ALB, CloudWatch và CloudFormation theo phạm vi; không tạo template/resource trong Skill chỉ tài liệu này.
3. Mô tả GitHub Actions build/test/package/release, least privilege, secrets, TLS/network, observability, backup và chi phí theo thông số đã xác nhận.
4. Thiết kế Flyway sequencing, compatibility, health/smoke check, rollback/forward recovery và điều kiện abort; không giả định rollback schema tự động.
5. Viết runbook, trách nhiệm/phê duyệt và release-readiness checklist; đánh dấu build/Test evidence chưa có là Pending; lưu docs/deployment/ và chuẩn bị review-deployment-design.

## 5. Output

Deployment design draft, runbook, traceability yêu cầu → hạ tầng/gate và release-readiness checklist; Impact Analysis.

## 6. Quality Checklist

Không đoán account/region/SLO/budget; không credential; migration/recovery và Human Approval gates rõ; design-ready khác release-ready.

## 7. Completion Criteria

Thiết kế sẵn sàng review; actual release vẫn cần build/Test được duyệt và chỉ thị deploy riêng.

## 8. Stop Conditions

Thiếu quyết định tác động security/cost/recovery: Q&A và dừng phần liên quan; yêu cầu thực thi AWS/deploy nằm ngoài Skill này.

## Templates and Quality Gates

Đọc trước khi thực hiện; links ở mục này tính từ thư mục Skill. Vị trí lưu artifact theo repository root và Output. Không đổi trigger hoặc cấp thêm quyền thực thi.

- Gates: [deployment-design](../../../ai/quality-gates.md#deployment-design), [deployment](../../../ai/quality-gates.md#deployment). Áp dụng thêm [common](../../../ai/quality-gates.md#common), [decision](../../../ai/quality-gates.md#decision), [approval](../../../ai/quality-gates.md#approval), [failure](../../../ai/quality-gates.md#failure).
- [deployment-design template](../../../ai/templates/deployment-design-template.md)
- [Matrix](../../../ai/templates/traceability-matrix-template.md) và [Impact Analysis](../../../ai/templates/impact-analysis-template.md) khi ghi/cập nhật nội dung tương ứng; chỉ link record hiện có nếu không thay đổi.
