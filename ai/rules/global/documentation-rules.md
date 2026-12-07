# Documentation Rules — HRM

| Metadata | Giá trị |
|---|---|
| Document ID | GLOBAL-DOC |
| Version | 1.1 |
| Status | **Approved — In AI Review** |
| Related Documents | `ai/rules/README.md`, `ai/rules/global/project-rules.md`, `ai/rules/global/ai-governance-rules.md`, `ai/context/requirement-context.md`, `ai/context/glossary.md`, `ai/templates/`, `ai/quality-gates.md` |

---

## Mục đích

Định nghĩa tiêu chuẩn viết tài liệu (Markdown) cho dự án HRM: template compliance, audience-first, traceability, bilingual terminology, status management.

---

## Rules

| Rule ID | Rule | Level | Reason | Verification Method |
|---|---|---|---|---|
| GLOBAL-DOC-01 | Mọi artifact (Requirement, Q&A, RD, BD, DD, Test Case, CR, IA, Deployment Design, Review Report, Traceability Matrix, OpenAPI, Migration) **bắt buộc** tuân thủ template tương ứng tại `ai/templates/`. Không bỏ qua section mandatory. | MUST | Consistency; template-driven development | Template compliance checklist per artifact type |
| GLOBAL-DOC-02 | Viết cho **đối tượng đọc** (Audience-first): Khách hàng/PO (business summary), BrSE/BA (traceability, Q&A), SE/Dev (flow, rule, AC), Tester (AC, data, authZ). Dùng bảng, Mermaid, ví dụ synthetic data. | MUST | Requirement-context.md §1; human-readable | Review: artifact có business summary, table, diagram cho non-tech reader |
| GLOBAL-DOC-03 | **Business-first**: Vấn đề nghiệp vụ → Yêu cầu chức năng → Business Rule → Acceptance Criteria. Không bắt đầu từ kỹ thuật (API, DB schema, class design) — đó là việc BD/DD. | MUST | Requirement-context.md §2; spec-driven | Check artifact structure: business section trước technical section |
| GLOBAL-DOC-04 | Mọi artifact phải có **Metadata frontmatter**: Document ID, Version, Status, Source, Related Documents, Domain, Owner. Status phải là: Approved/Implemented/Pending Review/Draft/Pending/Out of Scope/Proposed. | MUST | Traceability; project-rules.md GLOBAL-PROJ-09; project-status.md | Frontmatter check: 7 fields bắt buộc có, status valid |
| GLOBAL-DOC-05 | **ID Convention** nhất quán: `REQ-D{domain}-{short}`, `QA-D{domain}-{short}`, `RD-D{domain}-{short}`, `BD-D{domain}-{short}`, `DD-D{domain}-{short}`, `PERM-D{domain}-{short}` (ví dụ: `PERM-D01-AUTH`), `CTX-{name}`, `DEC-{number}`, `FIND-{gate}-{NNN}`. Domain: D01–D05. | MUST | Glossary §6; requirement-context.md §3 | ID pattern match regex check |
| GLOBAL-DOC-06 | **Traceability Matrix** bắt buộc trong RD, BD, DD, Test Case, Deployment Design, Review Report. Format 11 cột: Requirement, Q&A, RD/AC, BD, DD/API, Code/Migration, Test Case, Execution Result, Review/Approval Evidence, Coverage/Gap. | MUST | project-rules.md GLOBAL-PROJ-08; traceability-matrix-template.md | Matrix exists, 11 columns, bidirectional links |
| GLOBAL-DOC-07 | **Terminology** tuân thủ `ai/context/glossary.md`. Thuật ngữ kỹ thuật giữ tiếng Anh (JWT, RBAC, Flyway, OpenAPI). Thuật ngữ nghiệp vụ dùng tiếng Việt + English/Japanese trong ngoặc khi cần. Không tự tạo thuật ngữ mới. | MUST | Glossary approved; bilingual requirement | Term check against glossary.md |
| GLOBAL-DOC-08 | Phân biệt rõ **Confirmed** (đã Human Approve), **Proposed** (AI đề xuất), **Pending/Q&A** (chờ trả lời), **N/A - [lý do]**. Không để trống section, không gán Approved thiếu evidence. | MUST | project-rules.md GLOBAL-PROJ-09; documentation-rules.md GLOBAL-DOC-04 | Status label check per section |
| GLOBAL-DOC-09 | **Không trộn trách nhiệm** RD/BD/DD: RD không chứa class/method/API schema/SQL; BD không chứa validation logic chi tiết/error code/transaction/concurrency; DD không thay đổi business meaning. | MUST | Requirement-context.md §3; design-principles.md | Artifact content check per phase boundary |
| GLOBAL-DOC-10 | **Review & Human Approval Record** bắt buộc cuối mọi artifact: bảng cột AI Review/Target Version, Human Decision, Approver, Thời điểm+Múi giờ, Evidence/Phạm vi. Chỉ ghi khi có quyết định thực tế. | MUST | review-rules.md PHASE-REVIEW-08; requirement-context.md §6 | Record table exists, không dummy data |
| GLOBAL-DOC-11 | **Không chứa secret, password, API key, token, dữ liệu nhân viên thật** trong bất kỳ artifact nào (docs, template, test, migration, config example). File mẫu chỉ ghi tên biến + placeholder. | MUST | Security-rules.md GLOBAL-SEC-01; data policy | Grep check: no real secret pattern, no real PII |
| GLOBAL-DOC-12 | **Không âm thầm sửa artifact đã Approve**. Thay đổi baseline phải qua CR + Impact Analysis + Re-review + Human Approve (xem `global/change-management-rules.md`). Ghi Decision ID vào decision-log.md. | MUST | Change control; change-management-rules.md GLOBAL-CM-01 | Git history: commit message có CR ID, Decision ID |

---

## Exceptions

| Exception ID | Rule ID | Lý do | Phạm vi | Thời hạn | Approver / Ngày | Status |
|---|---|---|---|---|---|---|
| (none) | — | — | — | — | — | — |

---

## Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-GLOBAL-DOC v1.0 / Draft 2026-12-06 | **APPROVE RULES FOR REVIEW** | minhquyen3031994 | 2026-12-06 14:30 UTC+7 | Approved for AI Review with 15 other rule files |
| REVIEW-GLOBAL-DOC v1.1 / Fix FIND-RULES-009 | **FIX APPLIED** | AI Reviewer | 2026-12-06 16:10 UTC+7 | GLOBAL-DOC-05 example updated to PERM-D01-AUTH |

> **Versioning per** `change-management-rules.md` GLOBAL-CM-10: Version chỉ tăng khi có Human Approve. AI Review PASS ≠ version bump.