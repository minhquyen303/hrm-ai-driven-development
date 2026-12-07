---
name: review-rd
description: "Sử dụng khi review hoặc re-review RD trước BD; chỉ báo cáo, không tự sửa artifact đang review."
---

# review-rd

Áp dụng độc lập cho D01–D05 hoặc phạm vi liên domain; không cần chạy Skill tạo artifact trước nếu input đã có và hợp lệ. Khi bắt đầu, đọc AGENTS.md tại root, toàn bộ ai/context/, ai/rules/project-rules.md, **ai/rules/requirement-rules.md**, **ai/context/requirement-context.md**; đọc các rule chuyên đề theo bảng task trong AGENTS.md. Mọi đường dẫn trong Skill tính từ repository root.

Dùng gate (`ai/quality-gates.md`), Q&A (`ai/rules/requirement-rules.md`), traceability (`ai/rules/documentation-rules.md` GLOBAL-DOC-06, `ai/rules/review-rules.md` PHASE-REVIEW-10) và Impact Analysis (`ai/rules/change-management-rules.md` GLOBAL-CM-10), không định nghĩa policy nghiệp vụ mới. Chỉ dùng dữ liệu tổng hợp, không hardcode secret. Không tự commit, push, merge hoặc deploy. Tự chạy Skill khác không phải điều kiện để Skill này hoạt động; handoff chỉ là đề xuất task tiếp theo, không phải quyền vượt gate.

## 1. Purpose

Đánh giá RD có **đầy đủ/chính xác cho BD** bằng đối chiếu upstream — tuân thủ **Human-readable, Business-first, Requirement-driven**.

## 2. Input

- RD cần review với revision/hash (có thể là draft)
- Requirement và Q&A đã **Human Approved** đúng phiên bản/phạm vi
- Permission Matrix (PERM-D{domain}) Approved
- Traceability và review trước (nếu có re-review)
- Context: `ai/context/requirement-context.md`, `ai/rules/requirement-rules.md`

## 3. Preconditions

- Target có thể là draft; upstream **bắt buộc có Human Approval** đúng phạm vi
- Task chỉ cho phép review và ghi report, **không cấp quyền sửa target**
- Reviewer đọc `ai/checklists/requirement-review-checklist.md` trước khi bắt đầu

## 4. Execution Steps

1. **Chụp revision & Xác minh upstream**: Ghi Target RD revision/hash, Upstream REQ/QA/PERM version/hash, approval evidence (approver, thời điểm, phạm vi). Xác minh tất cả upstream đã Human Approved.

2. **Chạy Checklist Review**: Đối chiếu từng item trong `ai/checklists/requirement-review-checklist.md` (19 nhóm checklist). Ghi kết quả: ✅ Đạt / ❌ Không đạt / ⚠️ Cần làm rõ / N/A (+ lý do). Evidence: link section/line trong artifact.

3. **Đối chiếu chi tiết Affected ID**: Kiểm tra từng RD ID với upstream:
   - Coverage: Mọi REQ approved + Q&A Confirmed có RD mapping?
   - Consistency: Logic, business rules, data requirements, authorization nhất quán?
   - Correctness: Actor/Trigger/Precondition/Postcondition/Flow/Exception đúng nghiệp vụ?
   - Completeness: 11 section/Use Case, AC measurable, NFR measurable, BR tách riêng
   - Design Boundary: Không chứa class/method/API schema/SQL/DB design chi tiết (xem checklist #17)

4. **Ghi Finding**: Mỗi finding có:
   - Finding ID (RR-{domain}-{nnn})
   - Severity: **Critical** / **Major** / **Minor** (theo `ai/quality-gates.md#decision`)
   - Affected ID (RD ID hoặc missing-ID)
   - Upstream kỳ vọng / Evidence (section/line)
   - Thực tế / Evidence (section/line)
   - Tác động (Readiness/rủi ro cho BD)
   - Đề xuất sửa (không tự sửa target)
   - Trạng thái / Owner: Open/Resolved

5. **Severity Definition**:
   - **Critical**: Mất/lộ dữ liệu, vượt quyền, sai nghiêm trọng → FAIL
   - **Major**: Thiếu/sai requirement, logic, contract chặn BD → FAIL
   - **Minor**: Diễn đạt/trình bày không đổi nghĩa, không chặn BD → Ghi rõ, PASS cho phép

6. **Kết luận**:
   - **PASS** khi: Đủ evidence, coverage đầy đủ, **không Critical/Major**, không unknown chặn BD, Open Q&A = 0
   - **FAIL** khi: Có Critical/Major, hoặc thiếu upstream approval, hoặc unknown chặn BD
   - **NEED_HUMAN** khi: Cần quyết định nghiệp vụ từ Human cho finding/ambiguity
   - Minor được liệt kê rõ, không hạ severity để vượt gate

7. **Lưu Review Report** tại `ai/reviews/rd-{domain}-{revision}.md` theo `ai/templates/review-report-template.md`.
   - Re-review: Đối chiếu finding cũ với revision mới, không xóa lịch sử
   - **Không tự sửa target**, không tự gọi create/implement để sửa, không tự Human Approval

## 5. Output

Review Report (`ai/reviews/rd-{domain}-{revision}.md`) chứa:
- Phạm vi & Evidence đầu vào (Target/Upstream, version/hash, approval evidence)
- Checklist & Coverage (bảng checklist đầy đủ)
- Findings (bảng finding với severity/affected ID/proposed fix)
- Kiểm chứng & Re-review (lệnh, revision, kết quả)
- Kết luận: PASS/FAIL/NEED_HUMAN, Readiness cho BD, Critical/Major/Minor còn mở
- Review & Human Approval record (AI Review, Human decision Pending)

## 6. Quality Checklist (cho Reviewer tự kiểm tra report)

- [ ] Đã đối chiếu upstream Human Approval (REQ/QA/PERM version/scope/approver/date)
- [ ] Đã chạy toàn bộ `ai/checklists/requirement-review-checklist.md`
- [ ] Finding có: ID, Severity, Affected ID, Upstream kỳ vọng, Thực tế, Tác động, Đề xuất, Trạng thái
- [ ] Evidence truy xuất được (section/line trong artifact)
- [ ] Target artifact giữ nguyên (không bị sửa)
- [ ] Kết luận PASS/FAIL/NEED_HUMAN có căn cứ
- [ ] Minor findings liệt kê rõ, không chặn gate
- [ ] Re-review: finding cũ đã kiểm tra lại

## 7. Completion Criteria

- Report đầy đủ theo template
- Kết luận PASS/FAIL/NEED_HUMAN có căn cứ evidence
- **PASS chỉ hoàn tất AI Review** — phải có **Human Approval** cho RD trước chuyển BD gate
- FAIL trả về sửa theo task riêng (create-rd với CR/Impact Analysis)

## 8. Stop Conditions

- Thiếu artifact/approval/evidence upstream: ghi FAIL, nêu phần chưa đánh giá được
- Mâu thuẫn chưa giải quyết: ghi FAIL + Q&A
- Phát hiện secret/dữ liệu thật: FAIL, evidence che giá trị, báo vị trí
- Không suy đoán business rule, không tự sửa target

## 9. Templates and Quality Gates

Đọc trước khi thực hiện; links tính từ repository root.

- **Gates**: `ai/quality-gates.md#rd`. Áp dụng thêm `#common`, `#decision`, `#approval`, `#failure`
- **Context**: `ai/context/requirement-context.md`
- **Rules**: `ai/rules/requirement-rules.md`, `ai/rules/project-rules.md` (GLOBAL-PROJ-06,08,09,10), `ai/rules/review-rules.md` (PHASE-REVIEW-05,07,08,10), `ai/rules/ai-governance-rules.md` (GLOBAL-AI-06,07), `ai/rules/documentation-rules.md` (GLOBAL-DOC-06), `ai/rules/change-management-rules.md` (GLOBAL-CM-10)
- **Templates**: 
  - `ai/templates/rd-template.md` (target template để đối chiếu)
  - `ai/templates/review-report-template.md` (output report)
- **Checklist**: `ai/checklists/requirement-review-checklist.md` (bắt buộc chạy)
- **Matrix**: `ai/templates/traceability-matrix-template.md`
- **Impact Analysis**: `ai/templates/impact-analysis-template.md`

*Target template chỉ để đối chiếu/checklist, không ghi đè target. Report review là artifact riêng.*