# HRM — Phase Standard Structure

| Metadata | Giá trị |
| --- | --- |
| Document ID | HRM-SHARED-PHASE-STRUCT |
| Version | 1.0 |
| Status | **Approved — Baseline** |
| Source | `ai/context/development-workflow.md`, `ai/rules/phases/*`, `ai/checklists/*`, `ai/templates/*`, `.agents/skills/*` |
| Related Documents | [Global Rules](global-rules.md), [Project Context](project-context.md), [Technical Standard](technical-standard.md), [Document Standard](document-standard.md), [Review Standard](review-standard.md) |
| Domain / Owner | Governance HRM / Project Owner; creator: Codex |
| Handoff | SHARED STANDARD V1.0 — APPROVED BASELINE |

> S2 draft 0.1: chỉ định CORE tham chiếu, chưa có Independent Review hoặc Human Approval. Tuân thủ instruction hierarchy của môi trường, AGENTS.md/CLAUDE.md và approval riêng của nguồn; không thay baseline Phase 0/0.5A/S1. UNVERIFIED không phải quyết định công nghệ hoặc quyền triển khai.

---

## 1. Mục đích

File này định nghĩa **cấu trúc chuẩn cho 8 Phase-specific Standard** trong SDLC HRM. Mỗi phase có bộ artifact, rule, checklist, template, skill, prompt riêng. Shared Standard này chỉ cung cấp **template cấu trúc** — nội dung chi tiết nằm tại `ai/rules/phases/`, `ai/checklists/`, `ai/templates/`, `ai/prompts/`, `.agents/skills/`.

> **Lưu ý**: Cấu trúc này chỉ là khung tham chiếu. Việc tạo Phase-specific Standard thực tế (file riêng cho từng phase) là tùy chọn (OPTIONAL), phụ thuộc vào nhu cầu và Human Approval. Shared Standard không ép buộc mọi phase phải có file Standard riêng.

---

## 2. 8 Phases & Artifact Mapping

| Phase | Tên viết tắt | Artifact đầu ra chính | Rule file | Checklist | Template | Skill | Prompt (Generation) | Prompt (Review) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Requirement** | REQ | Requirement, Q&A | `requirement-rules.md` | `requirement-review-checklist.md` | `requirement-template.md`, `qa-template.md` | `analyze-requirement` | `prompt-analyze-requirement.md` | — |
| **Q&A** | QA | Q&A (cập nhật) | `requirement-rules.md` (Part B) | `requirement-review-checklist.md` (Part B) | `qa-template.md` | — | — | — |
| **RD** | RD | RD, AC/NFR | `rd-rules.md` | `rd-review-checklist.md` | `rd-template.md` | `create-rd`, `review-rd` | `prompt-create-rd.md` | `prompt-review-rd.md` |
| **BD** | BD | BD (Function-driven) | `bd-rules.md` | `bd-review-checklist.md` (17 categories) | `bd-template.md` | `create-bd`, `review-bd` | `prompt-create-bd.md` | `prompt-review-bd.md` |
| **DD** | DD | DD, OpenAPI, Flyway design | `dd-rules.md` | `dd-review-checklist.md` | `dd-template.md`, `openapi-template.md`, `migration-template.md` | `create-dd`, `review-dd` | `prompt-create-dd.md` | `prompt-review-dd.md` |
| **Code** | CODE | Code, Migration, Unit Test | `coding-rules.md` | `code-review-checklist.md` | `coding-standard-template.md`, `migration-template.md` | `implement-code`, `review-code` | `prompt-implement-code.md` | `prompt-review-code.md` |
| **Test** | TEST | Test Case, Test Result | `testing-rules.md` | `test-case-review-checklist.md`, `test-result-review-checklist.md` | `test-case-template.md` | `create-test-case`, `execute-test`, `review-test-case` | `prompt-create-test-case.md`, `prompt-execute-test.md` | `prompt-review-test-case.md` |
| **Deployment** | DEP | Deployment Design, Release Record | `deployment-rules.md` | `deployment-review-checklist.md` | `deployment-design-template.md` | `create-deployment-design`, `review-deployment-design` | `prompt-create-deployment-design.md` | `prompt-review-deployment-design.md` |

> **Lưu ý**: Cột Skill phản ánh trạng thái tại `shared/technical-standard.md` §11.1 — **15 SKILL.md files exist (EXISTS — Pending Human Approval, Operational status UNVERIFIED)**. "—" nghĩa là không có skill riêng cho phase này (ví dụ: Q&A dùng `analyze-requirement`). Q&A không có rule file riêng; được bao phủ bởi `requirement-rules.md`.

### 2.1 Agent Responsibility Mapping (CORE — Tham khảo cho triển khai Agent sau này)

Mapping dưới đây định hướng trách nhiệm ở mức khái niệm, không phải bằng chứng Agent đã triển khai.

| Phase/Task | Agent Role | Input | Responsibility | Output | Review/Handoff |
|---|---|---|---|---|---|
| Requirement Analysis | Analysis Agent | Stakeholder need, Context | Phân tích Requirement, xác định vấn đề cần làm rõ | Requirement, Q&A link | AI Review + Human Approval → Q&A |
| Q&A | Analysis Agent | Requirement, Questions | Tạo/quản lý Q&A, theo dõi Affected ID | Q&A (Confirmed) | AI Review + Human Approval → RD |
| RD | Requirement Agent | Requirement/Q&A Approved | Tạo RD, AC/NFR, Traceability Matrix | RD, AC/NFR | AI Review + Human Approval → BD |
| BD | Basic Design Agent | Approved RD, Architecture/ADR | Tạo BD Function-driven, Screen/Flow/Data/API/AuthZ/NFR | BD | AI Review + Human Approval → DD |
| DD | Detailed Design Agent | Approved RD/BD, Decisions | Tạo DD/OpenAPI, Data/Flyway design | DD, OpenAPI | AI Review + Human Approval → Code |
| Code | Coding Agent | Approved DD/OpenAPI | Implement Code/Migration/Unit Test, Build evidence | Code, Migration | AI Review + Human Approval → Test Case |
| Test Case | Test Case Agent | Approved Code, RD/BD/DD | Tạo Test Cases, Coverage mapping | Test Cases | AI Review + Human Approval → Test Execution |
| Test Execution | Testing Agent | Approved Code/Build, Test Cases | Thực thi Test, tổng hợp Run records/Defects | Test Results | AI Review + Human Approval → Deployment Design |
| Deployment Design | Deployment Agent | Approved RD/NFR, BD/DD/ADR | Tạo Deployment Design, Runbook, Readiness | Deployment Design | AI Review + Human Approval → Deployment |
| Deployment | Deployment Agent | Reviewed Build, Approved Design | Hỗ trợ Deployment (trong phạm vi cho phép), Post-run review | Release Record | Human Approval trước/sau thực thi |

> **Quy tắc**: Test Case và Test Execution thuộc cùng Test Phase nhưng tách trách nhiệm ở cấp task. Không mặc định 1 Phase = 1 Agent độc lập. Phân biệt Generation (tạo) và Review (kiểm tra độc lập) theo Review Standard.

---

## 3. Cấu trúc Phase-specific Standard (Template)

Mỗi Phase Standard (nếu tạo file riêng) tuân thủ cấu trúc sau:

```markdown
# HRM — {Phase} Standard

| Metadata | Giá trị |
| --- | --- |
| Document ID | HRM-PHASE-{SHORT} |
| Version | 0.1 |
| Status | Draft — Pending Independent Review |
| Source | ai/rules/phases/{phase}-rules.md, ai/checklists/..., ai/templates/..., .agents/skills/... |
| Related Documents | [Global Rules](../global-rules.md), [Project Context](../project-context.md), [Technical Standard](../technical-standard.md), [Document Standard](../document-standard.md), [Review Standard](../review-standard.md) |
| Domain / Owner | Governance HRM / Project Owner |

---

## 1. Mục đích
[Mô tả ngắn: artifact đầu ra, gate, scope phase này]

## 2. Input Gate (từ phase trước)
- Artifact IDs bắt buộc đã Approved
- Quality Gate checklist đã PASS

## 3. Output Gate (cho phase sau)
- Artifact IDs sẽ tạo
- Quality Gate checklist sẽ dùng

## 4. Phase Components (Thành phần Phase-specific Standard)

### 4.1 Component Definitions & Responsibilities

| Component | Responsibility |
|---|---|
| **Context** | Cung cấp thông tin đầu vào, bối cảnh nghiệp vụ và các upstream artifacts cần thiết. Phase-specific Context ưu tiên tham chiếu upstream artifacts và Shared Context, không duplicate nội dung không cần thiết. |
| **Rules** | Quy định và ràng buộc khi thực hiện công việc. Bao gồm Global Rules (bắt buộc) và Phase Rules (đặc thù). |
| **Skills** | Hướng dẫn cách thực hiện một nhiệm vụ cụ thể. Tham chiếu `.agents/skills/{skill-name}.md`. Trạng thái: **EXISTS — Pending Human Approval (Operational status UNVERIFIED)** per `shared/technical-standard.md` §11.1. |
| **Templates** | Định nghĩa cấu trúc trình bày và nội dung cần có cho artifact đầu ra. Compliance: GLOBAL-DOC-01. |
| **Prompts** | Chỉ dẫn AI thực hiện Generation (creation) hoặc Review. Phân biệt: `../ai/prompts/creation/` vs `../ai/prompts/review/`. |
| **Checklist** | Các tiêu chí cần kiểm tra khi Review. Mapping với Quality Gates. |
| **Schema** | Định nghĩa cấu trúc dữ liệu, kiểu dữ liệu hoặc ràng buộc phục vụ validation khi cần. Template chủ yếu định nghĩa cấu trúc trình bày; Schema định nghĩa cấu trúc dữ liệu có thể kiểm chứng bằng máy. Không yêu cầu mọi Phase phải có Schema riêng. |
| **Workflow** | Định nghĩa trình tự thực hiện, kiểm tra và Handoff. Input validation → Create artifact → Self-check → AI Review → Human Approval → Handoff. Blocker handling: GLOBAL-AI-16–24. |

### 4.2 Mandatory/Optional/N/A Classification (Proposed — Pending Human Approval)

Phân loại dưới đây là **đề xuất CORE**, chưa được Human Approve. Phase-specific Standard xác định classification phù hợp với phase mình.

| Component | Default Classification | Condition | Source/Reason |
|---|---|---|---|
| **Rules** (Global) | MANDATORY | Áp dụng mọi phase | `global-rules.md`, `development-workflow.md` |
| **Rules** (Phase) | MANDATORY | Phase có rule file riêng | `ai/rules/phases/{phase}-rules.md` |
| **Checklist** | MANDATORY | Quality Gate yêu cầu checklist | `quality-gates.md`, `review-rules.md` PHASE-REVIEW-09 |
| **Templates** | MANDATORY | Artifact đầu ra cần template | `documentation-rules.md` GLOBAL-DOC-01 |
| **Context** | MANDATORY | Cần upstream artifacts cho Input Gate | `development-workflow.md` |
| **Skills** | OPTIONAL | Tùy nhu cầu Agent, chưa operational | `technical-standard.md` §11.1 (UNVERIFIED) |
| **Prompts** (Generation) | OPTIONAL | Tùy nhu cầu Agent, chưa operational | `ai/prompts/creation/` |
| **Prompts** (Review) | OPTIONAL | Tùy nhu cầu Agent, chưa operational | `ai/prompts/review/` |
| **Schema** | OPTIONAL | Chỉ khi cần validation máy | Khung chung, không bắt buộc |
| **Workflow** | MANDATORY | Input/Output Gate + Review/Handoff quy trình | `development-workflow.md`, `review-rules.md` |

> **Quy tắc**: Không đánh dấu OPTIONAL đối với thành phần đang được tài liệu nguồn hoặc Quality Gate yêu cầu bắt buộc. N/A chỉ khi phase thực sự không áp dụng (có lý do). Classification này là **Proposed — Pending Human Approval**.

## 5. Shared Standard Inheritance & Compliance

Phase-specific Standard **phải tuân thủ** các Shared Standards sau:

| Shared Standard | Vai trò đối với Phase-specific Standard |
|---|---|
| **Project Context** (`project-context.md`) | Bối cảnh, phạm vi và thông tin dự án. Phase tham chiếu upstream artifacts từ đây. |
| **Global Rules** (`global-rules.md`) | Quy định chung và Governance. Bắt buộc tuân thủ GLOBAL-*. |
| **Technical Standard** (`technical-standard.md`) | Technology Stack, Architecture, Technical Constraints áp dụng. |
| **Document Standard** (`document-standard.md`) | Naming, Version, Status, Structure, Traceability áp dụng (GLOBAL-DOC-*). |
| **Review Standard** (`review-standard.md`) | Review Criteria, Evidence, Quality Gate, Human Approval áp dụng. |
| **Phase Standard Structure** (this file) | Cấu trúc chung để xây dựng Phase-specific Standard. |

- Chỉ áp dụng những điều khoản phù hợp với Phase và trạng thái Approval thực tế của tài liệu (Approved baseline > In AI Review > Draft).
- Phase-specific Standard được bổ sung nội dung đặc thù khi cần nhưng **KHÔNG tự ý vô hiệu hóa** các quy định bắt buộc từ Shared Standard.
- Không copy toàn bộ Shared Standard vào từng Phase Standard — chỉ tham chiếu.

## 6. Conflict Resolution (Tham chiếu `shared/global-rules.md` §6)

Xử lý mâu thuẫn tuân thủ Conflict Resolution Hierarchy đã xác minh tại S2.3 (`shared/global-rules.md` §6 — **4 loại xung đột**):

| Xung đột | Ưu tiên | Cơ sở |
|---|---|---|
| **Global Rules vs Phase-Specific Rules** | Global thắng | Global áp dụng mọi phase |
| **Rule cũ vs Rule mới (cùng file)** | Rule mới thắng | Version cao hơn, đã Human Approve |
| **Rule trong file vs Rule cross-reference** | Rule trong file thắng | Nguồn sở hữu (owner) quyết định |
| **Rule vs Context/Template đã Approve** | Context/Template thắng | Context/Template là artifact baseline |

> **Quy trình khi phát hiện xung đột** (theo `../ai/rules/README.md §6.2`):
> 1. **DỪNG** phần phụ thuộc xung đột
> 2. Ghi nhận xung đột vào Q&A (`../docs/qa/`)
> 3. Tạo Impact Analysis (xem `../ai/rules/global/change-management-rules.md`)
> 4. Xin Human quyết định (Approve rule nào / sửa rule nào / exception)
> 5. Cập nhật rule file liên quan sau khi có quyết định
>
> **Cấm**: Không tự quyết định nới lỏng gate hoặc bỏ qua rule vì xung đột. Không tự chọn interpret nào "hợp lý" (xem GLOBAL-AI-10).

- Phase-specific Standard **KHÔNG** tự định nghĩa hierarchy mới (ví dụ: mọi Shared Standard luôn ưu tiên tuyệt đối).
- Nếu Phase-specific Standard có nội dung mâu thuẫn với tài liệu nguồn: sử dụng quy trình trên.
- Giữ nguyên cơ chế Human Approval và Change Request hiện có (`change-management-rules.md`).

## 7. Rules (tham chiếu)
- Global Rules: [liệt kê GLOBAL-* áp dụng]
- Phase Rules: `../ai/rules/phases/{phase}-rules.md` (PHASE-{SHORT}-*)

## 8. Checklist (tham chiếu)
- File checklist: `../ai/checklists/{phase}-review-checklist.md`
- Mapping với Quality Gates

## 9. Templates (tham chiếu)
- Template artifact: `../ai/templates/{artifact}-template.md`
- Compliance: GLOBAL-DOC-01

## 10. Skills (tham chiếu)
- Skill names: `.agents/skills/{skill-name}.md` — **EXISTS — Pending Human Approval (Operational status UNVERIFIED)** per `shared/technical-standard.md` §11.1
- Prompt files (Generation): `../ai/prompts/creation/prompt-{skill}.md`
- Prompt files (Review): `../ai/prompts/review/prompt-{skill}.md`

## 11. Workflow & Handoff
- Input validation → Create artifact → Self-check → AI Review → Human Approval → Handoff
- Blocker handling: GLOBAL-AI-16–24

## 12. Trạng thái nguồn (tại 2026-12-09)
[Bảng status các file rule/checklist/template/skill của phase này]

## 13. Review & Human Approval Record
[Bảng record chuẩn]
```

---

## 4. Cross-cutting Elements (Áp dụng mọi Phase)

### 4.1 Global Rules (Bắt buộc mọi phase)
- `../ai/rules/global/project-rules.md` (GLOBAL-PROJ-*)
- `../ai/rules/global/ai-governance-rules.md` (GLOBAL-AI-*)
- `../ai/rules/global/documentation-rules.md` (GLOBAL-DOC-*)
- `../ai/rules/global/architecture-rules.md` (GLOBAL-ARCH-*)
- `../ai/rules/global/security-rules.md` (GLOBAL-SEC-*)
- `../ai/rules/global/git-rules.md` (GLOBAL-GIT-*)
- `../ai/rules/global/change-management-rules.md` (GLOBAL-CM-*)
- `../ai/rules/global/database-rules.md` (GLOBAL-DB-*)
- `../ai/rules/README.md`
- `../ai/context/development-workflow.md`

### 4.2 Quality Gates (theo `../ai/quality-gates.md`)
Mỗi phase có gate tương ứng với checklist và criteria riêng.

### 4.3 Traceability (GLOBAL-DOC-06)
Mọi artifact phase phải có Traceability Matrix **10 cột** theo kết quả đã được xác minh tại S2.5. Tham chiếu `shared/document-standard.md` §7.

### 4.4 Document Standard (GLOBAL-DOC-*)
Metadata, ID format, Versioning, Status labels, Naming, Template compliance.

### 4.5 Review Standard
Creator/Reviewer separation, Evidence-based, Finding format, Severity, Gate decision, Re-review, Approval record.

---

## 5. Phase Gate Flow (tóm tắt từ `development-workflow.md`)

```
REQ → (Gate: Requirement Review) → QA → (Gate: Q&A Review) → RD → (Gate: RD Review)
  → BD → (Gate: BD Review) → DD → (Gate: DD Review) → CODE → (Gate: Code Review)
  → TEST CASE → (Gate: Test Case Review) → TEST EXEC → (Gate: Test Execution Review)
  → DEPLOYMENT DESIGN → (Gate: Deployment Design Review) → DEPLOYMENT → (Gate: Deployment Review)
```

**Mỗi mũi tên = Handoff cần:** AI Review PASS + Human Approval cho artifact phiên bản cụ thể.

---

## 6. Trạng thái Baseline Phase Rules (tại 2026-12-09)

| Phase | Rule File | Version | Status |
| --- | --- | --- | --- |
| Requirement | `requirement-rules.md` | 1.0 | **Approved for AI Review** |
| RD | `rd-rules.md` | 1.0 | **Approved for AI Review** |
| BD | `bd-rules.md` | 1.0 | **Approved for AI Review** |
| DD | `dd-rules.md` | 1.0 | **Approved for AI Review** |
| Code | `coding-rules.md` | 1.0 | **Approved for AI Review** |
| Test | `testing-rules.md` | 1.0 | **Approved for AI Review** |
| Deployment | `deployment-rules.md` | 1.0 | **Approved for AI Review** |

> Tất cả 7 phase rule files đang **Approved for AI Review** (Human Approved 2026-12-06 Asia/Tokyo cho AI Review). Chờ Independent Review PASS và Human Approval baseline.

---

## 7. Maintenance

- Khi baseline phase rule/checklist/template/skill thay đổi (Human Approved), cập nhật file này và tăng version.
- Traceability: Ghi thay đổi vào `../ai/context/decision-log.md` kèm Decision ID.
- Không thay đổi lặng lẽ để match unapproved draft.

---

## 8. Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
| --- | --- | --- | --- | --- |
| Independent Re-review S2.7 / 0.1 | **APPROVE S2.7** | Project Owner | 2026-12-10 Asia/Tokyo | All 8 MUST FIX verified resolved; Targeted Fix for MF-04 & MF-07 consistent with S2.3/S2.5; no unauthorized Conflict Resolution; no regression; baseline protected; Ready for Human Approval |