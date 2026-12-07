---
name: review-deployment-design
description: "Sử dụng khi review hoặc re-review Deployment Design và runbook trước chuẩn bị release sau các gate; chỉ báo cáo, không tự sửa artifact đang review."
---

# review-deployment-design

Áp dụng độc lập cho D01–D05 hoặc phạm vi liên domain; không cần chạy Skill tạo artifact trước nếu input đã có và hợp lệ. Khi bắt đầu, đọc AGENTS.md tại root, toàn bộ ai/context/, ai/rules/project-rules.md; đọc các rule chuyên đề theo bảng task trong AGENTS.md. Mọi đường dẫn trong Skill tính từ repository root.

Dùng gate (`ai/quality-gates.md`), Q&A (`ai/rules/requirement-rules.md`), traceability (`ai/rules/documentation-rules.md` GLOBAL-DOC-06, `ai/rules/review-rules.md` PHASE-REVIEW-10) và Impact Analysis (`ai/rules/change-management-rules.md` GLOBAL-CM-10), không định nghĩa policy nghiệp vụ mới. Chỉ dùng dữ liệu tổng hợp, không hardcode secret. Không tự commit, push, merge hoặc deploy. Tự chạy Skill khác không phải điều kiện để Skill này hoạt động; handoff chỉ là đề xuất task tiếp theo, không phải quyền vượt gate.

## 1. Purpose

Đánh giá Deployment Design và runbook có đầy đủ/chính xác cho chuẩn bị release sau các gate bằng đối chiếu upstream.

## 2. Input

Deployment Design và runbook cần review với revision/hash; RD/NFR, BD, DD và ADR đã approve; build/Test evidence khi đánh giá release-readiness; traceability và review trước nếu có.

## 3. Preconditions

Target có thể là draft; upstream bắt buộc có approval đúng phạm vi. Task chỉ cho phép review và ghi report, không cấp quyền sửa target. Phân biệt design-ready với release-ready: thiếu build/Test approval chưa cản review thiết kế nếu được ghi Pending, nhưng chặn thực thi release.

## 4. Execution Steps

1. Chụp revision/hash target và upstream, xác minh approval và phạm vi; không yêu cầu target đã approve mới được review.
2. Đối chiếu từng affected ID với upstream; kiểm tra missing requirement, inconsistency và incorrect logic. Tập trung: AWS mapping, network/IAM/secrets, CloudFormation plan, GitHub Actions gate, Flyway sequencing, observability, recovery/abort và release-readiness.
3. Kiểm tra độ đầy đủ và chính xác để thực hiện chuẩn bị release sau các gate; kiểm tra traceability không đứt và không có yêu cầu tự thêm.
4. Ghi finding ID, Critical/Major/Minor, affected ID, evidence gồm đường dẫn/section/line hoặc symbol, upstream kỳ vọng, thực tế, tác động và đề xuất sửa. Thiếu ID thì chỉ ra missing-ID, không bịa ID.
5. Critical: nguy cơ mất/lộ dữ liệu, vượt quyền hoặc sai nghiêm trọng; Major: thiếu/sai requirement, logic hoặc contract chặn công đoạn sau; Minor: lỗi diễn đạt/trình bày không đổi nghĩa và không chặn bước sau.
6. Kết luận PASS chỉ khi đủ evidence, coverage đầy đủ và không còn Critical/Major hay unknown chặn bước sau; Minor được liệt kê rõ. Nếu không thì FAIL, kể cả thiếu upstream/approval khiến chưa đánh giá được. Không biến FAIL thành PASS vì chưa thể kiểm tra.
7. Lưu review report riêng tại ai/reviews/; re-review đối chiếu finding cũ với revision mới, không xóa lịch sử. Không tự sửa target, không tự gọi Skill create/implement để sửa và không tự Human Approval.

## 5. Output

Review report với scope/revision/hash, upstream approval evidence, coverage/traceability, finding table, hạn chế, readiness và kết luận PASS hoặc FAIL.

## 6. Quality Checklist

Đã so upstream approve; đủ missing/inconsistency/logic và readiness; evidence truy xuất được; findings có severity/affected ID/proposed fix; target giữ nguyên.

## 7. Completion Criteria

Report đầy đủ và kết luận PASS/FAIL có căn cứ. PASS chỉ hoàn tất AI Review, phải có Human Approval trước chuyển gate; FAIL trả về sửa theo task riêng.

## 8. Stop Conditions

Thiếu artifact/approval/evidence, mâu thuẫn chưa giải quyết hoặc phát hiện secret/dữ liệu thật: không suy đoán, ghi FAIL và Q&A (evidence che dữ liệu); dừng đánh giá phần bị chặn, không sửa target.

## Templates and Quality Gates

Đọc trước khi thực hiện; links ở mục này tính từ thư mục Skill. Vị trí lưu artifact theo repository root và Output. Không đổi trigger hoặc cấp thêm quyền thực thi.

- Gates: [deployment-design](../../../ai/quality-gates.md#deployment-design), [deployment](../../../ai/quality-gates.md#deployment). Áp dụng thêm [common](../../../ai/quality-gates.md#common), [decision](../../../ai/quality-gates.md#decision), [approval](../../../ai/quality-gates.md#approval), [failure](../../../ai/quality-gates.md#failure).
- [deployment-design template](../../../ai/templates/deployment-design-template.md)
- [review-report template](../../../ai/templates/review-report-template.md)
- [Matrix](../../../ai/templates/traceability-matrix-template.md) và [Impact Analysis](../../../ai/templates/impact-analysis-template.md) khi ghi/cập nhật nội dung tương ứng; chỉ link record hiện có nếu không thay đổi.
- Target template chỉ để đối chiếu/checklist, không ghi đè target. Report review là artifact riêng.
