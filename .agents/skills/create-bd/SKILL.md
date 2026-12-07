---
name: create-bd
description: "Sử dụng khi tạo hoặc sửa draft Basic Design từ RD đã duyệt theo từng chức năng, gồm hành vi nghiệp vụ, màn hình, luồng và thiết kế tổng thể; không triển khai source."
---

# create-bd

Áp dụng độc lập cho D01–D05 hoặc phạm vi liên domain nếu input hợp lệ. Đọc AGENTS.md, toàn bộ ai/context/, project-rules.md, documentation-rules.md và [Basic Design Rules](../../../ai/rules/basic-design-rules.md). Paths tính từ repository root.

## 1. Purpose

Chuyển approved RD thành BD business-first, dễ đọc, function-driven ở mức MVP và đủ rõ để independent reviewer đánh giá DD readiness.

## 2. Input

Approved Requirement/RD/Q&A trong scope; approved architecture/ADR/NFR; target BD nếu sửa; traceability, review/approval và change/Impact Analysis liên quan.

## 3. Preconditions

Xác minh source, version, scope và upstream Human Approval. Sửa approved baseline cần approved change proposal/Impact Analysis trước khi áp dụng. Thiếu RD hoặc quyết định business chặn chức năng: ghi Q&A, dừng phần phụ thuộc, tiếp tục phần độc lập đã duyệt.

## 4. Execution Steps

1. Đọc [Design Context](../../../ai/context/design-principles.md), [BD Rules](../../../ai/rules/basic-design-rules.md), [BD Template](../../../ai/templates/bd-template.md), [BD Checklist](../../../ai/checklists/bd-review-checklist.md), [BD Gate](../../../ai/quality-gates.md#bd), traceability và Impact Analysis.
2. Lập coverage map từ approved Requirement/Q&A/RD/AC tới function IDs. Tách Confirmed/Proposal/Q&A; không suy policy từ role/domain names.
3. Điền template theo thứ tự business overview/scope → actors → function list → overall flow → screens/navigation → per-function design → logical data/ERD → authorization → API/architecture → NFR → dependencies/impact → traceability/Q&A/review/approval.
4. Mỗi function mô tả purpose, actor, precondition/trigger, screen/wireframe nếu áp dụng, input/output, processing, business rules, exception flow, logical data processing, authorization intent, postcondition. N/A có lý do.
5. Viết dễ hiểu; ưu tiên bảng, ví dụ synthetic, wireframe và Mermaid hữu ích. Giữ MVP và BD boundary; physical schema/full API contract/class-method-annotation thuộc DD.
6. Rà 17 dimensions trong checklist; kiểm tra tính nhất quán; ghi Q&A và affected IDs, không tự trả lời.
7. Cập nhật traceability và proportional Impact Analysis. Lưu draft tại docs/bd/ và handoff riêng tới review-bd. Không tự nhận là independent reviewer/approval.

## 5. Output

BD draft, coverage/traceability map và Q&A/Impact Analysis nếu cần. Human Approval/downstream DD vẫn Pending. Không source code.

## 6. Quality Checklist

Đủ 12 template sections; mỗi function đủ trường/trace; N/A có lý do; business-first/readable/MVP; screen/flow/rules/exceptions/data/API/authorization nhất quán; Q&A/impact/approval state trung thực.

## 7. Completion Criteria

Draft đủ để independent review-bd chạy checklist/gate; nội dung chưa rõ được khoanh đúng scope; không handoff DD.

## 8. Stop Conditions

Thiếu upstream approval/baseline hoặc business decision chưa rõ: ghi Q&A và dừng phần phụ thuộc. Không sửa approved baseline nếu change chưa được duyệt. Không suy đoán.

## Templates and Quality Gates

- [BD Gate](../../../ai/quality-gates.md#bd), [common](../../../ai/quality-gates.md#common), [decision](../../../ai/quality-gates.md#decision), [approval](../../../ai/quality-gates.md#approval), [failure](../../../ai/quality-gates.md#failure).
- [Design Context](../../../ai/context/design-principles.md), [BD Rules](../../../ai/rules/basic-design-rules.md), [BD Template](../../../ai/templates/bd-template.md), [BD Checklist](../../../ai/checklists/bd-review-checklist.md).
- [Traceability](../../../ai/templates/traceability-matrix-template.md), [Impact Analysis](../../../ai/templates/impact-analysis-template.md), [Q&A](../../../ai/templates/qa-template.md), [Review Report](../../../ai/templates/review-report-template.md) as applicable.
