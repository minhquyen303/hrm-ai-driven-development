# Requirement Rules — HRM

| Metadata | Giá trị |
|---|---|
| Document ID | PHASE-REQ |
| Version | 1.1 |
| Status | **Approved — In AI Review** |
| Related Documents | `ai/rules/README.md`, `ai/rules/global/project-rules.md`, `ai/rules/global/ai-governance-rules.md`, `ai/rules/global/documentation-rules.md`, `ai/rules/global/change-management-rules.md`, `ai/context/requirement-context.md`, `ai/context/development-workflow.md`, `ai/context/glossary.md`, `ai/templates/requirement-template.md`, `ai/templates/qa-template.md`, `ai/templates/rd-template.md`, `ai/checklists/requirement-review-checklist.md`, `ai/quality-gates.md#requirement`, `ai/quality-gates.md#qa`, `ai/quality-gates.md#rd` |

---

## Mục đích

Định nghĩa quy tắc cho công đoạn **Requirement Analysis, Q&A, Requirement Definition (RD)**: phân loại yêu cầu, phát hiện thiếu/mâu thuẫn, Q&A structure, RD use case completeness, traceability.

---

## Rules

| Rule ID | Rule | Level | Reason | Verification Method |
|---|---|---|---|---|
| PHASE-REQ-01 | **Phân tích yêu cầu đầu vào**: Input = stakeholder need (hội thoại, email, doc, pasted content), context nghiệp vụ, artifact hiện có. Output = danh sách yêu cầu có ID ổn định (REQ-D{domain}-{nn}), phân loại, nguồn, trạng thái (Confirmed/Proposed/Open). | MUST | Requirement-context.md §1; traceability | Requirement artifact: ID, classification, source, status đầy đủ |
| PHASE-REQ-02 | **Phân loại yêu cầu bắt buộc** 5 loại: Functional (FR), Non-functional (NFR), Business Rule (BR), Constraint (CON), Data Requirement (DR). Mỗi loại có prefix, mô tả, ví dụ. Không để uncategorized. | MUST | Requirement-rules.md (old) §1.2; clarity | Requirement table: Type column ∈ {FR,NFR,BR,CON,DR} |
| PHASE-REQ-03 | **Out of Scope phải có lý do**: Chức năng KHÔNG làm trong MVP/phase này ghi rõ: REQ ID, Reason (deferred to phase 2, not needed, explicit decision), Future consideration. Không để "Pending" hoặc "TBD". | MUST | Requirement-rules.md (old) §6.4; scope control | Out of Scope table: Reason column không rỗng, không Pending |
| PHASE-REQ-04 | **Checklist phát hiện thiếu/mơ hồ/mâu thuẫn** (bắt buộc chạy khi phân tích): 12 checks: Actor thiếu, Trigger thiếu, Precondition thiếu, Postcondition thiếu, Main flow thiếu, Exception flow thiếu, Business Rule ngầm, Data requirement thiếu, Authorization thiếu, NFR không đo được, Out of Scope ngầm, Mâu thuẫn nội bộ/upstream. | MUST | Requirement-rules.md (old) §2.1; completeness | Checklist executed: all 12 items checked, finding recorded |
| PHASE-REQ-05 | **Xử lý khi phát hiện**: Thiếu/Mơ hồ → Tạo Q&A tại `docs/qa/` (template), ghi Affected ID, Impact, Blocked Scope. Mâu thuẫn → Tạo Q&A + Impact Analysis, dừng phần phụ thuộc, xin Human quyết định. **Không tự suy đoán**, không điền mặc định. | MUST | Requirement-rules.md (old) §2.2; no guessing | Q&A created for each finding; blocked scope documented |
| PHASE-REQ-06 | **Q&A Structure bắt buộc** 11 fields: Q&A ID (QA-D{domain}-{nn}), Affected ID/Nguồn, Câu hỏi (cụ thể, có ngữ cảnh), Lý do (Reason), Phương án đề xuất (Options, ≥2 + trade-off), Recommendation (AI), Tác động (Impact: RD/BD/DD/API/Test), Người trả lời (Role: PO/Business Lead/Tech Lead/Security Lead/DBA), Câu trả lời, Evidence/Ngày xác nhận, Trạng thái (Open/Answered/Confirmed), Phần bị chặn. | MUST | Requirement-rules.md (old) §4.2; traceability | Q&A file: all 11 fields populated per entry |
| PHASE-REQ-07 | **Q&A Status Rules**: Open = chưa có câu trả lời; Answered = có câu trả lời nhưng **chưa Human Confirm**; Confirmed = có câu trả lời + **bằng chứng Human Confirm** → mới dùng làm business rule. **AI Recommendation ≠ Human Answer** — không tự biến recommendation thành answer. | MUST | Requirement-rules.md (old) §4.3; governance | Q&A status = Confirmed chỉ khi có approver, timestamp, evidence link |
| PHASE-REQ-08 | **Q&A Decision Impact Table** bắt buộc: Mỗi Q&A Confirmed phải cập nhật bảng: Q&A ID, Requirement/RD/BD/DD cần cập nhật, Quyết định/tác động, CR nếu đổi baseline. | MUST | Requirement-rules.md (old) §4.4; change management | Impact table updated per Confirmed Q&A |
| PHASE-REQ-09 | **RD Use Case Completeness**: Mỗi Use Case trong RD **phải có 11 section**: Use Case ID/RD ID, Mục đích, Actor/Trigger, Precondition, Business Flow (Main), Exception/Alternative Flow, Business Rules, Functional Requirements, Data Requirements, Authorization, Postcondition, Acceptance Criteria, Nguồn yêu cầu. N/A phải có lý do. | MUST | Requirement-rules.md (old) §3; rd-rules.md | RD artifact: each UC has all 11 sections |
| PHASE-REQ-10 | **Business Rules (BR) tách riêng**: Mỗi BR có BR-ID duy nhất (BR-D{domain}-{nn}). Format: `BR-D01-01: Mật khẩu phải hash BCrypt cost=12`. Link nguồn: `REQ-D01-09 / QA-D01-01`. BR tách biệt FR — BR là logic/ràng buộc, FR là chức năng. | MUST | Requirement-rules.md (old) §5.2; traceability | BR table: BR-ID, logic, source link; not mixed with FR |
| PHASE-REQ-11 | **Acceptance Criteria (AC) kiểm chứng được**: Format **Given/When/Then** (ưu tiên) hoặc Measurable Criteria. Mỗi AC có AC-ID duy nhất (AC-D{domain}-{nn}). Link ngược RD ID, nguồn REQ/QA. AC cover: Happy path, Validation/Boundary, Exception, Authorization, State transition. | MUST | Requirement-rules.md (old) §5.3; testability | AC: Given/When/Then format; AC-ID; trace to RD/REQ/QA |
| PHASE-REQ-12 | **NFR có tiêu chí đo**: NFR-ID, Yêu cầu, Cách đo/mục tiêu (ví dụ: "Login < 500ms p95"), Nguồn. Không NFR mơ hồ như "hệ thống phải nhanh". | MUST | Requirement-rules.md (old) §5.4; measurability | NFR table: measurable target column populated |
| PHASE-REQ-13 | **Data Requirements trong RD**: Liệt kê entity, trường, kiểu, ràng buộc (NOT NULL, UNIQUE, CHECK, FK). Phân biệt: Owned by domain vs Cross-domain reference (read-only). Ghi rõ PK, FK, Index, Unique, Enum. **Không thiết kế chi tiết DB** (column length, partition) — việc DD. | MUST | Requirement-rules.md (old) §5.5; design boundary | Data req: logical level only; ownership clear |
| PHASE-REQ-14 | **Authorization Requirements trong RD**: Tham chiếu Permission Matrix (PERM-D{domain}-{shortname}). Data Scope Rules: Admin=All, Manager=Managed, Employee=Self. Enforcement point: Backend (Service layer). Default deny: không liệt kê = DENY. | MUST | Requirement-rules.md (old) §5.6; security | AuthZ section references Permission Matrix; data scope defined |
| PHASE-REQ-15 | **Traceability Matrix trong RD** bắt buộc: 11 cột (Requirement, Q&A, RD/AC, BD, DD/API, Code/Migration, Test Case, Execution Result, Review/Approval Evidence, Coverage/Gap). Backward: RD→REQ+QA. Forward: RD→AC,NFR,BD,DD,Code,Test. Cross-ref: Q&A→affected RD/BD/DD. | MUST | Requirement-rules.md (old) §5.7, §7; review-rules.md PHASE-REVIEW-10; documentation-rules.md GLOBAL-DOC-06 | Matrix exists, 11 cols, bidirectional links populated |
| PHASE-REQ-16 | **Consistency Checks trước Review** (bắt buộc self-check): [ ] Mọi REQ approved có RD mapping (no orphan REQ) [ ] Mọi Q&A Confirmed có RD mapping [ ] Mọi RD ID có ≥1 AC [ ] Mọi BR link về REQ/QA nguồn [ ] No duplicate/missing RD ID [ ] Data req consistent với Permission Matrix cross-domain FK [ ] Out of Scope REQ không xuất hiện trong UC/AC. | MUST | Requirement-rules.md (old) §7.2; gate readiness | Self-check list completed; all checks pass |
| PHASE-REQ-17 | **Versioning**: Requirement/Q&A/RD version: `v0.1, v0.2...` (draft) → `v1.0` (approved baseline). Thay đổi baseline đã approve → CR + Impact Analysis + Re-approval. AI Review PASS ≠ Human Approval — version chỉ tăng khi Human Approve. | MUST | Requirement-rules.md (old) §7.3; version control | Version in frontmatter; approval record matches version |
| PHASE-REQ-18 | **Design Boundary — Không làm trong Requirement/RD**: Class/method/interface design, API schema chi tiết, SQL/DDL/migration, DB physical design (index, partition, column length), Validation logic chi tiết (regex, custom validator), Error code/HTTP status mapping, Transaction boundary/isolation, Concurrency control, Sequence diagram chi tiết, Frontend component design, Security config chi tiết (CORS origins, CSP directives). | MUST | Requirement-rules.md (old) §8; phase separation | RD artifact: no design detail from forbidden list |
| PHASE-REQ-19 | **Self-check trước nộp Review** (bắt buộc): [ ] Mọi yêu cầu có evidence [ ] Không suy đoán (Confirmed/Proposed/Open rõ ràng) [ ] UC đủ 11 section [ ] AC Given/When/Then hoặc measurable [ ] NFR có tiêu chí đo [ ] BR tách riêng, có BR-ID [ ] Data req: trường, ràng buộc, ownership [ ] AuthZ tham chiếu Permission Matrix, data scope rõ [ ] Traceability matrix đầy đủ, no orphan [ ] Out of Scope có lý do [ ] Không secret/real data [ ] Terminology theo glossary.md. **Metadata check per GLOBAL-DOC-04** (không duplicate). | MUST | Requirement-rules.md (old) §9; gate readiness; FIND-RULES-012 resolution | Self-check list signed off before review request |
| PHASE-REQ-20 | **Review Criteria**: Xem `ai/checklists/requirement-review-checklist.md` — checklist chi tiết cho review-rd skill. Reviewer kiểm tra nội dung/logic, không chỉ format. Finding phải có: location, severity (Critical/Major/Minor/NEED_HUMAN), fix proposal. | MUST | Requirement-rules.md (old) §10; review-rules.md | Review report: findings với location, severity, fix proposal |

---

## Exceptions

| Exception ID | Rule ID | Lý do | Phạm vi | Thời hạn | Approver / Ngày | Status |
|---|---|---|---|---|---|---|
| (none) | — | — | — | — | — | — |

---

## Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-PHASE-REQ v1.0 / Draft 2026-12-06 | **APPROVE RULES FOR REVIEW** | minhquyen3031994 | 2026-12-06 14:30 UTC+7 | Approved for AI Review with 15 other rule files |
| REVIEW-PHASE-REQ v1.1 / Fix FIND-RULES-012 | **FIX APPLIED** | AI Reviewer | 2026-12-06 16:40 UTC+7 | PHASE-REQ-19: removed duplicate Metadata check (per GLOBAL-DOC-04) |

> **Versioning per** `change-management-rules.md` GLOBAL-CM-10: Version chỉ tăng khi có Human Approve. AI Review PASS ≠ version bump.