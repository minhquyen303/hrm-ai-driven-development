---
name: analyze-requirement
description: "Sử dụng khi phân tích yêu cầu đầu vào hoặc làm rõ Q&A cho bất kỳ domain; không tự tạo RD hay quyết định business rule còn thiếu."
---

# analyze-requirement

Áp dụng độc lập cho D01–D05 hoặc phạm vi liên domain; không cần chạy Skill tạo artifact trước nếu input đã có và hợp lệ. Khi bắt đầu, đọc AGENTS.md tại root, toàn bộ ai/context/, ai/rules/project-rules.md, **ai/rules/requirement-rules.md**, **ai/context/requirement-context.md**; đọc các rule chuyên đề theo bảng task trong AGENTS.md. Mọi đường dẫn trong Skill tính từ repository root.

Dùng gate (`ai/quality-gates.md`), Q&A (`ai/rules/requirement-rules.md`), traceability (`ai/rules/documentation-rules.md` GLOBAL-DOC-06, `ai/rules/review-rules.md` PHASE-REVIEW-10) và Impact Analysis (`ai/rules/change-management-rules.md` GLOBAL-CM-10), không định nghĩa policy nghiệp vụ mới. Chỉ dùng dữ liệu tổng hợp, không hardcode secret. Không tự commit, push, merge hoặc deploy. Tự chạy Skill khác không phải điều kiện để Skill này hoạt động; handoff chỉ là đề xuất task tiếp theo, không phải quyền vượt gate.

## 1. Purpose

Chuẩn hóa nhu cầu, nhận diện khoảng trống và chuẩn bị Requirement/Q&A để review. Đảm bảo **Human-readable, Business-first, Requirement-driven**.

## 2. Input

- Nhu cầu stakeholder có nguồn (hội thoại, email, document, pasted content)
- Phạm vi domain (D01–D05)
- Context: `ai/context/project-overview.md`, `ai/context/business-context.md`, `ai/context/tech-stack.md`, `ai/context/architecture.md`, `ai/context/glossary.md`
- Requirement và Q&A hiện có nếu có (để cập nhật)

## 3. Preconditions

- Task phân tích được giao
- Đầu vào ban đầu được phép chưa hoàn chỉnh
- Không yêu cầu RD/BD/DD để bắt đầu Requirement

## 4. Execution Steps

1. **Trích xuất & Phân loại**: Tách mục tiêu, vấn đề nghiệp vụ, actor/stakeholder, system goals, in/out scope. Phân loại yêu cầu: FR, NFR, BR, CON, DR. Gán Requirement ID ổn định (REQ-D{domain}-{nn}). Ghi nguồn evidence.

2. **Phát hiện khoảng trống**: Chạy checklist phát hiện (xem `ai/rules/requirement-rules.md#2.1`):
   - Actor thiếu, Trigger thiếu, Precondition thiếu, Postcondition thiếu
   - Main flow thiếu, Exception flow thiếu
   - Business Rule ngầm, Data requirement thiếu, Authorization thiếu
   - NFR không đo được, Out of Scope ngầm
   - Mâu thuẫn nội bộ, Mâu thuẫn upstream

3. **Tạo Q&A**: Với mỗi điểm thiếu/mơ hồ/mâu thuẫn, tạo Q&A tại `docs/qa/` theo `ai/templates/qa-template.md`:
   - Q&A ID ổn định, Affected ID, Câu hỏi, **Lý do**, **Phương án đề xuất (≥2 options + trade-off)**, **AI Recommendation**, **Tác động (RD/BD/DD/API/Test IDs)**, Người trả lời, Trạng thái
   - **Quan trọng**: AI Recommendation ≠ Human Answer. Chỉ Confirmed mới dùng làm business rule.

4. **Soạn/cập nhật Requirement**: Draft tại `docs/requirements/` theo `ai/templates/requirement-template.md`:
   - Metadata đầy đủ, Phân biệt Confirmed/Proposed/Open
   - Traceability matrix Requirement ↔ Q&A (Planned RD target)

5. **Self-check**: Chạy `ai/checklists/requirement-review-checklist.md` (section 1-5, 13, 18) trước khi nộp review.

6. **AI Review & Human Approval**: Yêu cầu review Requirement + Q&A. Chỉ chuyển create-rd sau khi **AI Review PASS + Human Approval**.

## 5. Output

- Draft Requirement (`docs/requirements/REQ-D{domain}-{shortname}.md`)
- Draft Q&A (`docs/qa/QA-D{domain}-{shortname}.md`)
- Traceability: Nguồn → Requirement → Q&A → Planned RD
- Impact Analysis (nếu cập nhật baseline)
- AI Review report tại `ai/reviews/req-{domain}-{revision}.md` theo `review-report-template.md`

## 6. Quality Checklist

- [ ] Mọi nhu cầu có nguồn evidence
- [ ] Phân loại đúng FR/NFR/BR/CON/DR
- [ ] Phạm vi cơ bản không bị mở rộng (scope creep)
- [ ] Out of Scope có lý do cụ thể (không Pending/TBD)
- [ ] Câu hỏi có tác động rõ (blocked RD/BD/DD IDs)
- [ ] Q&A có ≥2 phương án + trade-off + AI Recommendation
- [ ] Không tự trả lời Q&A (chờ Human Confirm)
- [ ] Traceability matrix đầy đủ
- [ ] Không chứa secret/dữ liệu thật
- [ ] Terminology theo glossary

## 7. Completion Criteria

- Requirement và Q&A draft hoàn chỉnh
- Self-check passed
- AI Review PASS
- **Human Approval** cho Requirement và Q&A (đúng version/scope)
- Chỉ sau đó mới chuyển `create-rd`

## 8. Stop Conditions

- Nguồn không rõ, yêu cầu mâu thuẫn hoặc còn Q&A Open/Answered chặn phạm vi RD: dừng quyết định phụ thuộc, vẫn có thể hoàn tất danh sách Q&A
- Thiếu Human Approval cho Requirement/Q&A: không chạy create-rd

## 9. Templates and Quality Gates

Đọc trước khi thực hiện; links tính từ repository root.

- **Gates**: `ai/quality-gates.md#requirement`, `#qa`. Áp dụng thêm `#common`, `#decision`, `#approval`, `#failure`
- **Context**: `ai/context/requirement-context.md`
- **Rules**: `ai/rules/requirement-rules.md`, `ai/rules/project-rules.md` (GLOBAL-PROJ-06,08,09,10), `ai/rules/review-rules.md` (PHASE-REVIEW-05,07,08,10), `ai/rules/ai-governance-rules.md` (GLOBAL-AI-06,07), `ai/rules/documentation-rules.md` (GLOBAL-DOC-06), `ai/rules/change-management-rules.md` (GLOBAL-CM-10)
- **Templates**: 
  - `ai/templates/requirement-template.md`
  - `ai/templates/qa-template.md`
  - `ai/templates/review-report-template.md`
- **Checklist**: `ai/checklists/requirement-review-checklist.md`
- **Matrix**: `ai/templates/traceability-matrix-template.md`
- **Impact Analysis**: `ai/templates/impact-analysis-template.md`

*Chỉ link record hiện có nếu không thay đổi nội dung tương ứng.*