---
name: review-bd
description: "Sử dụng khi review hoặc re-review Basic Design trước DD; đối chiếu upstream đã approve, checklist function-driven và DD readiness; chỉ báo cáo, không tự sửa target."
---

# review-bd

Áp dụng độc lập cho D01–D05 hoặc scope liên domain. Đọc AGENTS.md, toàn bộ ai/context/, project-rules.md, documentation-rules.md và [Basic Design Rules](../../../ai/rules/basic-design-rules.md). Paths tính từ repository root.

## 1. Purpose

Independent AI Review xác định BD có đúng upstream, dễ hiểu, đầy đủ theo function và sẵn sàng cho DD không.

## 2. Input

BD target/revision/hash; approved Requirement/Q&A/RD/AC, architecture/ADR/NFR; traceability; [BD Checklist](../../../ai/checklists/bd-review-checklist.md); lịch sử review/fix nếu re-review.

## 3. Preconditions

Upstream cần approval đúng scope/version. Target có thể là draft. Reviewer độc lập với người tạo/sửa revision đang review; nếu không xác lập được, ghi NEED_HUMAN và đề nghị reviewer khác. Review chỉ tạo report, không sửa target.

## 4. Execution Steps

1. Ghi hash/revision target và upstream; xác minh approval/scope. Đọc [Design Context](../../../ai/context/design-principles.md), [BD Rules](../../../ai/rules/basic-design-rules.md), [BD Template](../../../ai/templates/bd-template.md), [Checklist](../../../ai/checklists/bd-review-checklist.md), [BD Gate](../../../ai/quality-gates.md#bd) và report cũ.
2. So approved Requirement/RD/Q&A/ADR với BD theo từng ID/function; tìm missing coverage, unsupported additions, inconsistency và incorrect logic.
3. Đánh giá đủ 17 checklist items. Với từng function kiểm tra purpose, actor, preconditions, screen, input/output, processing, rules, exceptions, data, authorization và postcondition; N/A phải có lý do.
4. Đánh giá human readability/business-first, consistency của screen/flow/logical data/API responsibility/authorization/NFR/dependency, MVP scope và BD/DD boundary.
5. Kiểm tra traceability và DD readiness: không còn business behavior phải đoán. Phân biệt điểm cần human judgment với blocker theo gate.
6. Mỗi finding ghi ID, Critical/Major/Minor, affected ID, expected/actual evidence (path/section/line), impact và proposed fix. Không bịa upstream IDs. Ghi evidence hoặc N/A rationale từng checklist item.
7. Kết luận PASS/FAIL/NEED_HUMAN theo gate. PASS chỉ khi đủ evidence, không Critical/Major/blocking unknown. NEED_HUMAN chỉ ra quyết định cần người có thẩm quyền; nếu block completeness thì readiness/gate vẫn FAIL cho đến khi được trả lời và re-review. Thiếu upstream approval/evidence là FAIL.
8. Lưu report tại ai/reviews/. Re-review đối chiếu finding cũ và revision mới. Workflow: FAIL → fixer task/revision riêng → independent re-review → Human Approval. Không sửa target, không tự gọi fixer, không ghi approval.

## 5. Output

Review report theo [template](../../../ai/templates/review-report-template.md): PASS/FAIL/NEED_HUMAN, checklist results, finding/severity/evidence/affected IDs/fix proposal, DD readiness, limitations, Human Approval Pending. Target giữ nguyên.

## 6. Quality Checklist

Upstream approval và target hash/scope ghi rõ; đủ 17 dimensions/evidence; missing requirements/inconsistency/logic/readiness/MVP/boundary xét đủ; finding có severity/affected ID/evidence/impact/fix; reviewer độc lập; không sửa target; không nhầm PASS với approval.

## 7. Completion Criteria

Report có conclusion evidence-based và đối chiếu finding cũ nếu re-review. PASS hoàn tất AI Review; dừng chờ Human Approval trước DD. FAIL/NEED_HUMAN chặn downstream liên quan.

## 8. Stop Conditions

Thiếu target/upstream/approval/evidence, reviewer không độc lập, business conflict, secret/dữ liệu nhân viên thật: ghi FAIL/NEED_HUMAN theo gate, tạo/link Q&A nếu cần, che dữ liệu và dừng phần không đánh giá được. Không sửa tài liệu review.

## Templates and Quality Gates

- [BD Gate](../../../ai/quality-gates.md#bd), [common](../../../ai/quality-gates.md#common), [decision](../../../ai/quality-gates.md#decision), [approval](../../../ai/quality-gates.md#approval), [failure](../../../ai/quality-gates.md#failure).
- [Design Context](../../../ai/context/design-principles.md), [BD Rules](../../../ai/rules/basic-design-rules.md), [BD Template](../../../ai/templates/bd-template.md), [BD Checklist](../../../ai/checklists/bd-review-checklist.md).
- [Review Report](../../../ai/templates/review-report-template.md), [Traceability](../../../ai/templates/traceability-matrix-template.md), [Q&A](../../../ai/templates/qa-template.md), [Impact Analysis](../../../ai/templates/impact-analysis-template.md) as applicable.
