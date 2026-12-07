# Development Workflow

## Quy trình đã xác nhận

Requirement → Q&A → RD → BD → DD → Code → Test → Deployment.

Mỗi công đoạn có AI Review và Human Approval; lặp công đoạn để sửa nếu cần. AI không tự approve đầu ra.

## Đầu vào, đầu ra và tiêu chí chuyển bước

| Công đoạn | Đầu vào | Đầu ra / vị trí | Tiêu chí review và duyệt |
| --- | --- | --- | --- |
| Requirement | Nhu cầu stakeholder, context | Scope, mục tiêu, yêu cầu tại docs/requirements/ | Rõ mục tiêu/actor/giới hạn; ghi câu hỏi |
| Q&A | Requirement và câu hỏi | Câu hỏi/trả lời tại docs/qa/ | Câu trả lời có nguồn; giải quyết điểm ảnh hưởng scope sắp thiết kế |
| RD | Requirement và Q&A đã duyệt | Use case, rules, AC, NFR tại docs/rd/ | Kiểm chứng được; không còn unknown chặn scope |
| BD | RD đã duyệt | Function-driven business-first design tại docs/bd/ theo [Context](design-principles.md), [Rules](../rules/basic-design-rules.md), [Template](../templates/bd-template.md), [Checklist](../checklists/bd-review-checklist.md), [Gate](../quality-gates.md#bd) | Creator draft → independent review checklist → FAIL: fix revision riêng → re-review → Human Approval đúng revision. Readable, traceable, đủ function/DD-ready; không suy business |
| DD | RD/BD đã duyệt | Chi tiết API/data/validation/authorization/error/transaction tại docs/dd/, OpenAPI tại docs/api/ | Đủ implement/test; nhất quán; chỉ bắt đầu sau BD PASS + Human Approval |
| Code | DD/OpenAPI đã duyệt | Frontend/backend và migration cần thiết | Đúng design; AI review, kiểm tra phù hợp, human review |
| Test | Code và AC đã duyệt | Plan/kết quả tại tests/ | Evidence, defect, quyết định; Human Approval kết quả |
| Deployment | Build và test đã duyệt | Runbook/release tại docs/deployment/, infra/CI | Plan được duyệt trước chạy; verify và duyệt kết quả |

Unit test có thể chạy trong Code; Test stage kiểm tra tích hợp theo scope đã duyệt.

## BD handoff

Creator và Independent Reviewer là hai vai trò tách biệt. Reviewer report PASS, FAIL hoặc NEED_HUMAN kèm evidence, severity, affected IDs và proposed fix. FAIL quay lại task sửa riêng/revision mới; reviewer re-review finding cũ/mới nhưng không sửa target. NEED_HUMAN yêu cầu quyết định người có thẩm quyền; nếu chặn completeness thì gate đóng. Chỉ PASS rồi Human Approval cho đúng BD scope/revision/hash mới cho phép DD. AI PASS hoặc duyệt template không phải Human Approval.

## AI Review record

Lưu `ai/reviews/<scope>-<stage>-<revision>.md`: scope/artifact/revision, approved inputs, evidence/findings, fixes/open questions và readiness. Không biến suy đoán thành requirement.

## Human Approval record

Lưu tại ai/approvals/ hoặc tham chiếu hội thoại/PR truy xuất được: stage/scope/version, approver thực tế, timestamp/timezone, quyết định, review link và evidence. Thiếu evidence thì Pending; AI không ghi Approve.

## Trạng thái và thay đổi

- Đã xác nhận cần nguồn yêu cầu hoặc bằng chứng Human Approval.
- Proposal chờ xác nhận chưa phải quyết định.
- Unknown ghi Q&A, người trả lời và affected scope.
- Chuyển bước cần Review + Human Approval đúng version, không còn blocker.
- Đổi artifact approved cần Impact Analysis, review/approval lại phần ảnh hưởng; giữ history.
- Trace Requirement → Q&A → RD → BD → DD → Code/PR → Test → Release qua ID/link; quy ước ID chi tiết cần xác nhận.

## GitHub Actions / deployment direction

Pipeline có thể kiểm tra build/lint/tests/API sau khi thiết kế được duyệt. AWS release cần secrets, image, migration, rollout, verification và rollback design. CI không thay approval.

## Trạng thái

Implementation plan khởi tạo đã được duyệt; điều này không phê duyệt nghiệp vụ. Bộ chuẩn BD mới là proposal chờ Human Approval, áp dụng prospective; không áp dụng hồi tố lên BD hiện có.
