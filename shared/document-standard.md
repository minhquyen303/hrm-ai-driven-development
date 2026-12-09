# HRM — Shared Document Standard

| Metadata | Giá trị |
| --- | --- |
| Document ID | HRM-SHARED-DOC |
| Version | 1.0 |
| Status | **Approved — Baseline** |
| Source | `ai/rules/global/documentation-rules.md`, `ai/templates/*`, `ai/checklists/README.md`, `ai/context/glossary.md`, `ai/context/decision-log.md`, `docs/cr/claude-code-standard-s1.md` |
| Related Documents | [Global Rules](global-rules.md), [Technical Standard](technical-standard.md), [Review Standard](review-standard.md), [Phase Standard Structure](phase-standard-structure.md) |
| Domain / Owner | Governance HRM / Project Owner; creator: Codex |
| Handoff | SHARED STANDARD V1.0 — APPROVED BASELINE |

> S2 draft 0.1: chỉ dẫn CORE tham chiếu, chưa có Independent Review hoặc Human Approval. Tuân thủ instruction hierarchy của môi trường, AGENTS.md/CLAUDE.md và approval riêng của nguồn; không thay baseline Phase 0/0.5A/S1. UNVERIFIED không phải quyết định công nghệ hoặc quyền triển khai.

---

## 1. Mục đích

File này là **entry point CORE** cho Document Standard dùng chung. Định nghĩa format, metadata, naming, traceability cho tất cả artifact trong dự án HRM. **Chỉ liệt kê tham chiếu và quy ước cốt lõi**, không duplicate template nội dung.

---

## 2. Document ID Format

Nguồn xác nhận chính: GLOBAL-DOC-05 và template từng artifact. Các format CODE/TR/DEP-DES/ADR/SKILL/PROMPT và numeric-only RD/BD/DD trong bảng dưới là **UNVERIFIED** như chuẩn toàn dự án; chỉ là ví dụ draft, không enforce. Không đổi ID artifact hiện có hoặc dùng ví dụ JWT refresh token để mở scope MVP.

| Loại Artifact | Format | Ví dụ |
| --- | --- | --- |
| Requirement | `REQ-D{domain}-{nn}` | `REQ-D01-01` |
| Q&A | `QA-D{domain}-{nn}` | `QA-D01-03` |
| RD | `RD-D{domain}-{nn}` | `RD-D01-04` |
| BD | `BD-D{domain}-FN-{nn}` | `BD-D01-FN-01` |
| DD | `DD-D{domain}-{nn}` | `DD-D01-01` |
| Code/Module | `CODE-{module}-{nn}` | `CODE-AUTH-01` |
| Test Case | `TC-D{domain}-{nn}` | `TC-D01-01` |
| Test Result | `TR-D{domain}-{nn}` | `TR-D01-01` |
| Deployment Design | `DEP-DES-{nn}` | `DEP-DES-01` |
| Change Request | `CR-{yyyy}-{mm}-{dd}-{nnn}` | `CR-2026-12-07-001` |
| Impact Analysis | `IA-{CR-ID}` | `IA-CR-2026-12-07-001` |
| Review Report | `REVIEW-{gate}-{scope}-{rev}` | `REVIEW-BD-D01-01` |
| Blocker Report | `BLOCKER-{YYYYMMDD}-{NNN}` | `BLOCKER-20261209-001` |
| Decision Record | `DEC-{nnn}` | `DEC-013` |
| ADR | `ADR-{nnn}` | `ADR-001` |
| Permission Matrix | `PERM-D{domain}-{id}` | `PERM-D01-AUTH` |
| Context | `CTX-{name}` | `CTX-README` |
| Rule | `GLOBAL-{short}` / `PHASE-{short}` | `GLOBAL-PROJ`, `PHASE-BD` |
| Checklist | `{GATE}-REVIEW-CHECKLIST` | `BD-REVIEW-CHECKLIST` |
| Template | `{artifact}-TEMPLATE` | `BD-TEMPLATE` |
| Skill | `SKILL-{name}` | `SKILL-CREATE-BD` |
| Prompt | `PROMPT-{type}-{name}` | `PROMPT-REVIEW-BD` |
| Standard (Shared) | `HRM-SHARED-{short}` | `HRM-SHARED-TECH` |

> **Nguồn**: `../ai/rules/global/documentation-rules.md` (GLOBAL-DOC-01–12), `../ai/context/glossary.md`, `../ai/templates/*` frontmatter.

---

## 3. Versioning (Semantic Versioning)

Theo GLOBAL-CM-10: draft 0.x → first approved 1.0 → minor 1.1 → breaking 2.0, chỉ bump khi Human Approve. Schema ba phần MAJOR.MINOR.PATCH dưới đây là **UNVERIFIED** như yêu cầu bắt buộc; không chuyển version baseline sang ba phần.

| Version | Format | Khi nào bump |
| --- | --- | --- |
| **MAJOR** | `X.0.0` | Breaking change: structure change, rule removal, gate change |
| **MINOR** | `x.Y.0` | Feature addition: new section, new rule, new checklist item (backward compatible) |
| **PATCH** | `x.y.Z` | Fix: typo, clarification, link update, status label fix (no semantic change) |

**Quy tắc** (theo `../ai/rules/global/change-management-rules.md` GLOBAL-CM-10):
- Version chỉ tăng khi **Human Approve**.
- AI Review PASS ≠ version bump.
- Draft versions dùng `0.x` (ví dụ `0.1`, `0.2`).
- Baseline đầu tiên là `1.0`.

---

## 4. Status Labels (theo nguồn)

Mọi artifact có `Status` theo GLOBAL-DOC-04 và template tương ứng; bảng dưới là nhãn diễn giải, không tạo enum mới thay nguồn. Proposed/Pending/Out of Scope theo nguồn vẫn hợp lệ.

| Status | Ý nghĩa | Gate tiếp theo |
| --- | --- | --- |
| **Draft** | Đang tạo/chỉnh sửa, chưa submit review | — |
| **Pending Review** | Đã submit, chờ AI Review | AI Review |
| **Approved — In AI Review** | Nhãn lịch sử tại nguồn; không chứng minh AI Review PASS hoặc Human Approval baseline | Tra approval record đúng scope |
| **Approved — Baseline** | Human Approved, là baseline chính thức | Next phase / Implementation |
| **Implemented** | Code/infra đã implement và verified | — |
| **Deprecated** | Không còn dùng, giữ cho lịch sử | — |
| **Rejected** | Human Reject, ghi lý do | Rework / New version |

> Không gán `Approved` nếu thiếu Human Approval evidence. Deprecated/Rejected trong bảng là UNVERIFIED như enum chung; không áp thêm trạng thái bắt buộc.

### 4.1 Status Transition Rules (CORE — per `../ai/context/development-workflow.md` §9–12, §24–26, §32–44)

Bảng dưới mô tả luồng chuyển trạng thái tối thiểu, dựa trên quy trình đã xác nhận. **AI Review PASS ≠ Human Approval ≠ Baseline Approval**.

| Current Status | Required Action | Responsible Actor | Next Status | Approval Requirement | Source Reference |
|---|---|---|---|---|---|
| **Draft** | Hoàn tất draft, self-check checklist | Creator | **Pending Review** | — | `development-workflow.md` §9 |
| **Pending Review** | AI Review (theo gate checklist) | AI Reviewer | **Approved — In AI Review** (nếu PASS) / **Draft** (nếu FAIL/NEED_HUMAN) | AI Review PASS | `development-workflow.md` §10–12, §24–26 |
| **Approved — In AI Review** | Human Approver review AI report | Human Approver (PO/Tech Lead/Domain Owner) | **Approved — Baseline** (nếu Approve) / **Draft** (nếu Request Changes/Reject) | **Human Approval bắt buộc** (7 trường: stage/scope/version, approver, timestamp+timezone, decision, review link, evidence, accepted minor) | `development-workflow.md` §32–34; `review-rules.md` PHASE-REVIEW-08 |
| **Approved — Baseline** | Bắt đầu implement / chuyển phase sau | Implementer / Next Phase Owner | **Implemented** (khi code/infra verified) | — | `development-workflow.md` §9, §36–44 |
| **Approved — Baseline** | Cần thay đổi nội dung (CR) | Requester | **Draft** (version mới) | **CR + Impact Analysis + Human Approve** (GLOBAL-CM-01, 02, 04) | `change-management-rules.md` GLOBAL-CM-01, 02, 04, 05 |
| **Implemented** | Không còn sử dụng / thay thế | Owner | **Deprecated** | Human Approve (record reason) | `change-management-rules.md` GLOBAL-CM-10, 11 |
| **Pending Review** | Human yêu cầu sửa (NEED_HUMAN) | Human Approver | **Draft** | Human decision recorded | `development-workflow.md` §26, §32–34 |
| **Rejected** | Tạo version mới từ đầu | Creator | **Draft** | — | `development-workflow.md` §36–44 |

> **Lưu ý quan trọng**:
> - **AI Review PASS không đồng nghĩa Human Approval** (xem `development-workflow.md` §7, §26, §34; `review-rules.md` PHASE-REVIEW-05, 08).
> - **Human Approval không đồng nghĩa Baseline tự động** — chỉ khi Human Approve artifact đúng version/scope mới thành baseline (GLOBAL-CM-10).
> - Các transition đánh dấu **PROPOSED — PENDING HUMAN APPROVAL** nếu nguồn chưa quy định chi tiết (như Deprecated flow). Không mô tả như quy định đang có hiệu lực.

---

## 5. Frontmatter Metadata (Bắt buộc)

GLOBAL-DOC-04 yêu cầu metadata: Document ID, Version, Status, Source, Related Documents, Domain, Owner. Giữ format của template nguồn (nhiều file dùng bảng Markdown); **YAML-only là UNVERIFIED**, không bắt buộc chuyển định dạng. Ví dụ YAML dưới đây chỉ minh họa:

```yaml
---
Document ID: <theo format §2>
Version: <semver §3>
Status: <enum §4>
Source: <nguồn yêu cầu / CR / decision>
Related Documents: [<ID, link, version, approval evidence>]
Domain / Scope: <Domain và MVP scope>
Owner / Updated: <Người phụ trách / thời điểm + múi giờ>
---
```

**Trường mở rộng** (tuỳ artifact):
- `Approval Record`: Human Approval evidence (approver, timestamp, scope, decision, review link)
- `AI Review`: Review ID, result, findings link, reviewer/date
- `Traceability Summary`: Upstream/downstream IDs (theo matrix §7)

> **Nguồn**: `../ai/rules/global/documentation-rules.md` (GLOBAL-DOC-01–12), `../ai/templates/*` frontmatter.

---

## 6. Naming Convention (File & Artifact)

Các naming pattern dưới đây chỉ là ví dụ, **UNVERIFIED** nếu không có quy định/approval nguồn. Branch và commit convention theo GLOBAL-GIT-05 còn Pending Human Decision; không enforce hotfix hay một format mới.

| Đối tượng | Convention | Ví dụ |
| --- | --- | --- |
| **File Markdown** | `kebab-case.md` | `d01-auth-bd.md`, `requirement-template.md` |
| **File trong docs/** | `docs/{type}/{domain}-{artifact}.md` | `docs/bd/d01-auth-bd.md`, `docs/rd/d01-auth-rd.md` |
| **Artifact ID** | Theo §2 Document ID Format | `BD-D01-FN-01` |
| **Directory** | `kebab-case` | `ai/context/domains/`, `ai/rules/phases/` |
| **Branch Git** | `feature/{short-desc}`, `hotfix/{short-desc}` | `feature/shared-standard`, `hotfix/auth-token-expiry` |
| **Commit** | Conventional Commits: `type(scope): message` | `docs(governance): update draft references` |
| **Variable/Code** | Theo coding convention (`../ai/rules/phases/coding-rules.md`) | `employeeService`, `leaveBalanceDto` |

---

## 7. Traceability Matrix (theo GLOBAL-DOC-06 và traceability-matrix-template.md)

Dùng template traceability cho artifact thuộc phạm vi GLOBAL-DOC-06. Nguồn quy định cột (GLOBAL-DOC-06, traceability-matrix-template.md).

### 7.1 Column Definition — Source Comparison

| # | GLOBAL-DOC-06 (Rule) | traceability-matrix-template.md (Template v2) | Document Standard (This File) |
|---|---|---|---|
| 1 | Requirement | Requirement | Requirement |
| 2 | Q&A | Q&A | Q&A |
| 3 | RD/AC | RD / AC | RD / AC |
| 4 | BD | BD | BD |
| 5 | DD/API | DD / API | DD / API |
| 6 | Code/Migration | Code File/Symbol / Migration | Code / Migration |
| 7 | Test Case | Test Case | Test Case |
| 8 | Execution Result | Execution Result | Execution Result |
| 9 | Review/Approval Evidence | Review / Approval Evidence | Review / Approval Evidence |
| 10 | Coverage/Gap | Coverage / Gap | Coverage / Gap |
| 11 | *(Rule states "11 cột" but lists only 10 items)* | *(Template has 10 columns)* | *(Previously added Reserved/Extension — REMOVED)* |

> **SOURCE DISCREPANCY NOTE**: GLOBAL-DOC-06 states "Format 11 cột" but enumerates only 10 column names. The Approved template (v2, Pending Human Approval) has exactly 10 columns. Per Conflict Resolution (S2.3, `global-rules.md` §6): **Rule in file vs Rule cross-reference → Rule in file wins** (owner decides). Since template is the implementable artifact and Rule text is ambiguous, **this standard aligns with the Template (10 columns)**. The 11th "Reserved/Extension" column previously added in this document has been removed. If future Human Approval adds an 11th column to template, this standard will be updated via CR.

### 7.2 Traceability Matrix Columns (Aligned with Template v2)

| Cột | Nội dung | Ví dụ |
| --- | --- | --- |
| 1. Requirement | `REQ-D{domain}-{nn}` | `REQ-D01-01` |
| 2. Q&A | `QA-D{domain}-{nn}` | `QA-D01-03` |
| 3. RD / AC | `RD-D{domain}-{nn}` / `AC-{nn}` | `RD-D01-04` / `AC-01` |
| 4. BD | `BD-D{domain}-FN-{nn}` | `BD-D01-FN-01` |
| 5. DD / API | `DD-D{domain}-{nn}` / `API-{nn}` | `DD-D01-01` / `API-AUTH-01` |
| 6. Code / Migration | `CODE-{module}-{nn}` / `V{version}__` | `CODE-AUTH-01` / `V1.0.0__init` |
| 7. Test Case | `TC-D{domain}-{nn}` | `TC-D01-01` |
| 8. Execution Result | `TR-D{domain}-{nn}` | `TR-D01-01` |
| 9. Review / Approval Evidence | Review ID / Approval Record | `REVIEW-BD-D01-01` / `Approval: BD-D01 v1.0 by PO on 2026-12-09` |
| 10. Coverage / Gap | % covered, missing IDs | `100%` / `AC-05 missing` |

**Bidirectional**: Backward trace (artifact → upstream) + Forward trace (artifact → downstream, `Pending/Not created` nếu chưa có).

> **Nguồn**: `../ai/templates/traceability-matrix-template.md` (Template v2 — Pending Human Approval), `../ai/rules/global/documentation-rules.md` (GLOBAL-DOC-06), `../ai/checklists/traceability-review-checklist.md`, `../ai/quality-gates.md#common`.

---

## 8. Template Compliance

| Artifact | Template nguồn | Bắt buộc sử dụng |
| --- | --- | --- |
| Requirement | `../ai/templates/requirement-template.md` | ✅ |
| Q&A | `../ai/templates/qa-template.md` | ✅ |
| RD | `../ai/templates/rd-template.md` | ✅ |
| BD | `../ai/templates/bd-template.md` | ✅ |
| DD | `../ai/templates/dd-template.md` | ✅ |
| Code/Migration | `../ai/templates/coding-standard-template.md`, `../ai/templates/migration-template.md` | ✅ |
| Test Case | `../ai/templates/test-case-template.md` | ✅ |
| Deployment Design | `../ai/templates/deployment-design-template.md` | ✅ |
| Change Request | `../ai/templates/change-request-template.md` | ✅ |
| Impact Analysis | `../ai/templates/impact-analysis-template.md` | ✅ |
| Review Report | `../ai/templates/review-report-template.md` | ✅ |
| Traceability Matrix | `../ai/templates/traceability-matrix-template.md` | ✅ |
| Blocker Report | `../ai/templates/blocker-report-template.md` | ✅ |
| OpenAPI | `../ai/templates/openapi-template.md` | ✅ |

**Quy tắc** (GLOBAL-AI-13, GLOBAL-DOC-*):
- Không bỏ qua section bắt buộc của template.
- Không thêm section không có trong template trừ khi có lý do ghi rõ.
- N/A section phải có lý do.

---

## 9. Glossary Governance

| Quy tắc | Mô tả |
| --- | --- |
| Thuật ngữ nghiệp vụ & kỹ thuật **bắt buộc** tra `../ai/context/glossary.md` trước khi dùng | `../ai/rules/global/documentation-rules.md` (GLOBAL-DOC-*) |
| Thuật ngữ mới → tạo Q&A, xin Human confirm, sau đó thêm vào glossary | `../ai/context/glossary.md`, `../ai/rules/phases/requirement-rules.md` |
| Không tự tạo viết tắt/terminology mới không có trong glossary | GLOBAL-AI-15, CMN-15 |
| ID format tuân quy ước §2 | CMN-14 |

---

## 10. Decision Log Format

Mọi quyết định quan trọng (architecture, tech, scope, policy) ghi vào `../ai/context/decision-log.md`:

| Trường | Nội dung |
| --- | --- |
| Decision ID | `DEC-{nnn}` (sequence) |
| Date | YYYY-MM-DD Asia/Tokyo |
| Decision | Nội dung quyết định ngắn gọn |
| Reason | Lý do, trade-off, evidence |
| Source | CR ID / Meeting / Discussion link |
| Status | `Approved` / `Proposed` / `Superseded` |
| Approver | Tên + role |
| Related Artifacts | Danh sách artifact ID bị ảnh hưởng |

> **Nguồn**: `../ai/context/decision-log.md`, `../ai/rules/global/change-management-rules.md` (GLOBAL-CM-*).

---

## 11. Baseline Document Lifecycle (CORE — per `../ai/rules/global/change-management-rules.md` GLOBAL-CM-01, 02, 03, 04, 05, 09, 10, 11)

Phần này tóm tắt cách xử lý tài liệu đã **Approved — Baseline** khi cần thay đổi, thay thế hoặc ngừng sử dụng. **Không tự ý sửa, xóa hoặc ghi đè baseline đã Human Approve**.

### 11.1 Core Principles

| Nguyên tắc | Mô tả | Source |
|---|---|---|
| **No Silent Changes** | Không âm thầm sửa artifact đã Approve. Mọi thay đổi baseline phải qua CR + IA + Human Approve. | GLOBAL-CM-01, 12 |
| **Version Bump on Human Approve** | Version chỉ tăng khi có Human Approve. AI Review PASS ≠ version bump. | GLOBAL-CM-10 |
| **Dependency Order** | Cập nhật artifact theo thứ tự: Requirement → Q&A → RD → BD → DD → Code → Test → Deployment Design. | GLOBAL-CM-05 |
| **Decision Log** | Mọi thay đổi baseline ghi `DEC-{nnn}` vào `decision-log.md`. Superseded decisions giữ lịch sử. | GLOBAL-CM-09 |
| **Traceability Sync** | Cập nhật Traceability Matrix cho artifact bị ảnh hưởng. Orphan link → FAIL gate. | GLOBAL-CM-08 |

### 11.2 Lifecycle Scenarios

| Scenario | Required Actions | Approval Required | Version Change |
|---|---|---|---|
| **Sửa đổi tài liệu Baseline** (business logic, design, API, schema) | 1. Tạo CR + IA<br>2. Human Approve scope<br>3. Cập nhật artifact (theo dependency order)<br>4. AI Review + Human Approve mỗi artifact mới<br>5. Ghi Decision Log | **CR + IA + Human Approve** (GLOBAL-CM-01, 02, 04) | Minor (1.1) or Major (2.0) per GLOBAL-CM-10 |
| **Sửa typo/format không đổi meaning** | 1. AI Review only<br>2. Human Approve via lightweight record | AI Review + Lightweight Human Approve | Patch (1.0.1) or Minor per GLOBAL-CM-05 Exception |
| **Tài liệu không còn dùng / thay thế bởi version mới** | 1. Tạo CR ghi lý do<br>2. Human Approve deprecation<br>3. Cập nhật status → **Deprecated**<br>4. Giữ artifact cũ cho history | Human Approve deprecation | No version bump on deprecated artifact |
| **Phân biệt Approved for AI Review vs Approved Baseline** | - **Approved — In AI Review**: Human Approved *để AI Review* (nhãn lịch sử), chưa phải baseline thực thi<br>- **Approved — Baseline**: Human Approved *để implement*, là baseline chính thức | Baseline chỉ khi Human Approve artifact đúng version/scope để implement | Baseline version = Human Approved version (GLOBAL-CM-10) |

> **PROPOSED — PENDING HUMAN APPROVAL**: Quy trình **Archive** (di chuyển file cũ sang thư mục archive) và **Supersede** (ghi rõ artifact mới thay thế artifact cũ) chưa được định nghĩa chi tiết trong tài liệu nguồn hiện tại. Khuyến nghị: không tự tạo cơ chế archive/supersede cho đến khi có Human Approval quy trình này. Hiện tại: giữ artifact cũ tại vị trí, cập nhật status = Deprecated, ghi Decision Log.

---

## 12. Trạng thái Template nguồn (tại 2026-12-09)

Đọc literal metadata/header từng nguồn; Pending template không được Shared Standard tự promote thành approved. Nhãn lịch sử không tự mang nghĩa approval mới.

> **RISK NOTE**: 10/14 templates là **Pending Human Approval** — không phải Approved Baseline. Shared Standard chỉ tham chiếu, không tự promote status.

| Template | Version | Status | Risk Note |
| --- | --- | --- | --- |
| requirement-template.md | v2 | **Pending Human Approval** | NOT BASELINE |
| bd-template.md | v2 | **Pending Human Approval** | NOT BASELINE |
| rd-template.md | v2 | **Pending Human Approval** | NOT BASELINE |
| dd-template.md | v2 | **Pending Human Approval** | NOT BASELINE |
| coding-standard-template.md | v1 | **Pending Human Approval** | NOT BASELINE |
| qa-template.md | v2 | **Pending Human Approval** | NOT BASELINE |
| change-request-template.md | v2 | **Pending Human Approval** | NOT BASELINE |
| impact-analysis-template.md | v2 | **Pending Human Approval** | NOT BASELINE |
| deployment-design-template.md | v2 | **Pending Human Approval** | NOT BASELINE |
| openapi-template.md | v1 | **Pending Human Approval** | NOT BASELINE |
| migration-template.md | 1.0 | Approved — In AI Review (nhãn nguồn) | Approved for AI Review only |
| review-report-template.md | 1.0 | Approved — In AI Review (nhãn nguồn) | Approved for AI Review only |
| traceability-matrix-template.md | v2 | **Pending Human Approval** | NOT BASELINE |
| blocker-report-template.md | v1.0 | **Approved** | BASELINE |

---

## 13. Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
| --- | --- | --- | --- | --- |
| Independent Re-review S2.5 / 0.1 | **PASS** | Independent Reviewer | 2026-12-10 Asia/Tokyo | MF-01 (Status Transition Rules): PASS; MF-02 (Traceability Matrix): PASS; MF-03 (Baseline Document Lifecycle): PASS; Overall: PASS; Remaining MUST FIX: None; Handoff: READY FOR HUMAN APPROVAL |
| Human Approval S2.5 | **APPROVE S2.5** | Project Owner | 2026-12-10 Asia/Tokyo | User approval message in this conversation |