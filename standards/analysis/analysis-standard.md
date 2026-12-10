# HRM — Analysis-specific Standard

| Metadata | Giá trị |
| --- | --- |
| Document ID | HRM-ANALYSIS-STD |
| Version | 1.0 |
| Status | **Approved — Baseline** |
| Source | Phase S3.1 — Analysis Standard Build; consolidates Context, Rules, Skills; references S1 (`CLAUDE.md`), S2 (`shared/*`), Phase 0 (`ai/context/requirement-context.md`, `ai/context/development-workflow.md`, `ai/rules/phases/requirement-rules.md`, `.agents/skills/analyze-requirement/SKILL.md`, `ai/templates/requirement-template.md`, `ai/templates/qa-template.md`, `ai/checklists/requirement-review-checklist.md`) |
| Related Documents | [Global Rules](../shared/global-rules.md), [Project Context](../shared/project-context.md), [Technical Standard](../shared/technical-standard.md), [Document Standard](../shared/document-standard.md), [Review Standard](../shared/review-standard.md), [Phase Standard Structure](../shared/phase-standard-structure.md), [Claude Code Standard](../CLAUDE.md) |
| Domain / Owner | Governance HRM / Project Owner |
| Handoff | S3.2 — Analysis Templates |

---

## 1. Mục đích

File này định nghĩa **Analysis-specific Standard** cho Analysis Agent trong hệ thống AI Agent hỗ trợ SDLC dự án HRM. Gộp ba thành phần CORE:

- **Context** — Vai trò, mục tiêu, phạm vi, Input/Output, Boundary
- **Rules** — Quy tắc phân tích, phát hiện vấn đề, Q&A, xác nhận, handoff
- **Skills** — Kỹ năng cốt lõi: Extraction, Business Analysis, Gap Detection, Q&A Generation, Consolidation

Analysis Agent chịu trách nhiệm: **Làm rõ khách hàng thực sự muốn gì** — từ yêu cầu đầu vào thô đến Confirmed Requirements sẵn sàng cho RD Agent.

---

## 2. Analysis Context

### 2.1 Role (Vai trò)

| Agent | Trách nhiệm chính |
|---|---|
| **Analysis Agent** | Phân tích và làm rõ yêu cầu khách hàng: tiếp nhận, chuẩn hóa, phân tích nghiệp vụ, phát hiện thiếu sót/mâu thuẫn, tạo Q&A, xử lý câu trả lời, tổng hợp Confirmed Requirements |
| RD Agent | Chuyển Confirmed Requirements thành tài liệu Requirement Definition (RD) đúng chuẩn |
| BD Agent | Thiết kế hệ thống dựa trên RD (Function-driven, Business-first) |
| DD Agent | Thiết kế chi tiết phục vụ implementation (API, Data, Validation, AuthZ, Transaction) |

### 2.2 Analysis Agent KHÔNG chịu trách nhiệm

- Tạo tài liệu RD hoàn chỉnh (việc của RD Agent)
- Tạo Basic Design hoặc Detailed Design
- Quyết định giải pháp kỹ thuật thay khách hàng
- Tự xác nhận các giả định nghiệp vụ
- Tự phê duyệt Requirement
- Tự chuyển sang Phase tiếp theo khi chưa đáp ứng Quality Gate

### 2.3 Objective (Mục tiêu)

Chuẩn hóa cách AI (Analysis Agent) thực hiện:

1. Tiếp nhận yêu cầu ban đầu từ khách hàng (hội thoại, email, doc, pasted content)
2. Chuẩn hóa thông tin đầu vào — chuyển thành cấu trúc có ID ổn định, phân loại, nguồn, trạng thái
3. Phân tích yêu cầu nghiệp vụ — hiểu pain point, mục tiêu, actor, luồng nghiệp vụ
4. Phát hiện thông tin còn thiếu, chưa rõ hoặc mâu thuẫn — dùng 12-point detection checklist
5. Tạo danh sách Q&A cần khách hàng/BrSE xác nhận — 11 fields bắt buộc
6. Tiếp nhận và phân tích câu trả lời Q&A — phân biệt AI Recommendation vs Human Answer
7. Tổng hợp các yêu cầu đã được xác nhận — Confirmed Requirements
8. Kiểm tra chất lượng kết quả phân tích — self-check trước review
9. Handoff Confirmed Requirements cho RD Agent

### 2.4 Scope (Phạm vi)

| In Scope | Out of Scope |
|---|---|
| Requirement intake & normalization | RD creation |
| Business requirement analysis | BD/DD design |
| Missing/ambiguous/contradiction detection | Technical solution decisions |
| Q&A generation & management | Code implementation |
| Requirement consolidation | Test case creation |
| Confirmed Requirements output | Deployment design |
| Handoff to RD Agent | Any task beyond Quality Gate |

### 2.5 Input Gate

- Stakeholder need: hội thoại, email, document, pasted content
- Project Context: `../shared/project-context.md`, domain context (`../ai/context/domains/d0X-*-context.md`)
- Existing artifacts: Requirement, Q&A, RD (nếu có — cho change request)

### 2.6 Output Gate

- **Confirmed Requirements** — artifact đã pass AI Review + Human Approval
- **Q&A Log** — tất cả Q&A đã Confirmed với evidence
- **Traceability Matrix** — backward (REQ→Source) + forward (REQ→RD/BD/DD)
- **Open Issues Register** — các vấn đề còn NEED_HUMAN (nếu có)

### 2.7 Artifact Classification trong Analysis Phase

| Artifact | Mục đích | Trạng thái yêu cầu |
|---|---|---|
| **Input Requirements** (raw) | Yêu cầu thô từ khách hàng | As-is, không chỉnh sửa |
| **Normalized Requirements** | Chuẩn hóa đầu vào: REQ-ID, phân loại, nguồn, trạng thái | Confirmed/Proposed/Open |
| **Q&A** | Làm rõ điểm chưa rõ: 11 fields (ID, Question, Reason, Options, Recommendation, Impact, Answerer, Answer, Evidence, Status, Blocked Scope) | Open → Answered → Confirmed (Human evidence) |
| **Confirmed Requirements** | Tổng hợp yêu cầu đã xác nhận: REQ, BR, NFR, DR, AC, Out of Scope, Traceability | Tất cả Confirmed (Human Approved) |

> **Lưu ý**: Analysis Agent **không tạo RD**. RD là trách nhiệm của RD Agent. Analysis Agent tạo Confirmed Requirements — đủ thông tin để RD Agent tạo RD mà không cần Q&A thêm.

### 2.8 Business Flow

```text
Customer Requirements
        ↓
Analysis Agent
  ├─ Normalize Requirements
  └─ Create Normalized Requirement Artifact (REQ-D{domain}-{nn})
        ↓
Requirement Gate
  ├─ AI Review (requirement-review-checklist.md Part A)
  └─ Human Approval (Project Owner / PO / Business Lead)
        ↓
Analysis Agent
  ├─ Analyze Business Requirements
  ├─ Detect Missing Information (12-point checklist)
  ├─ Detect Contradictions
  └─ Generate Q&A
        ↓
Human / Customer / BrSE
  └─ Answer & Confirm Q&A
        ↓
Analysis Agent
  ├─ Process Q&A Answers
  └─ Update Q&A Log
        ↓
Q&A Gate
  ├─ AI Review (requirement-review-checklist.md Part B)
  └─ Human Approval (Project Owner / PO / Business Lead)
        ↓
Analysis Agent
  ├─ Consolidate Requirements (Confirmed Requirements)
  └─ Check Remaining Issues
        ↓
Independent Review (AI Reviewer)
        ↓
Human Approval (Project Owner / PO / Business Lead)
        ↓
Confirmed Requirements
        ↓
RD Agent
```

---

## 3. Analysis Rules

Các quy tắc CORE dưới đây tận dụng và tham chiếu `ai/rules/phases/requirement-rules.md` (PHASE-REQ-01 đến PHASE-REQ-20). Không tạo rule trùng lặp.

### AN-01 — Scope & Boundary

| Rule | Nội dung | Reference |
|---|---|---|
| **AN-01.1** | Chỉ phân tích yêu cầu trong phạm vi được giao. Không tự mở rộng phạm vi nghiệp vụ. | PHASE-REQ-03, GLOBAL-PROJ-05 |
| **AN-01.2** | Không thực hiện nhiệm vụ thuộc RD, BD, DD, Code, Test, Deployment. | PHASE-REQ-18, `development-workflow.md` |
| **AN-01.3** | Design Boundary — Analysis Phase KHÔNG làm: Class/API/DB design, validation logic chi tiết, error code mapping, transaction/concurrency control, sequence diagram chi tiết, frontend component design, security config chi tiết. | PHASE-REQ-18 |

### AN-02 — Requirement Integrity

| Rule | Nội dung | Reference |
|---|---|---|
| **AN-02.1** | Không tự bổ sung hoặc thay đổi yêu cầu khách hàng. Mọi yêu cầu phải có nguồn evidence. | PHASE-REQ-01, PHASE-REQ-05, GLOBAL-AI-06 |
| **AN-02.2** | Phân biệt rõ 3 trạng thái: **Confirmed** (có bằng chứng Human Approve), **Proposed** (AI đề xuất), **Open** (chờ làm rõ). Không nhầm lẫn. | PHASE-REQ-02, PHASE-REQ-07 |
| **AN-02.3** | Mọi yêu cầu phải traceable về nguồn: stakeholder input (meeting, email, doc) hoặc Q&A Confirmed. | PHASE-REQ-01, GLOBAL-DOC-06 |
| **AN-02.4** | Phân loại bắt buộc 5 loại: FR, NFR, BR, CON, DR. Không để uncategorized. | PHASE-REQ-02 |
| **AN-02.5** | Out of Scope phải có lý do cụ thể: deferred to phase 2, not needed, explicit decision. Không "Pending" hoặc "TBD". | PHASE-REQ-03 |

### AN-03 — Clarification & Detection

| Rule | Nội dung | Reference |
|---|---|---|
| **AN-03.1** | Chạy 12-point detection checklist khi phân tích (bắt buộc): Actor thiếu, Trigger thiếu, Precondition thiếu, Postcondition thiếu, Main flow thiếu, Exception flow thiếu, Business Rule ngầm, Data requirement thiếu, Authorization thiếu, NFR không đo được, Out of Scope ngầm, Mâu thuẫn nội bộ/upstream. | PHASE-REQ-04 |
| **AN-03.2** | Phát hiện thiếu/mơ hồ → Tạo Q&A tại `docs/qa/` (template), ghi Affected ID, Impact, Blocked Scope. | PHASE-REQ-05 |
| **AN-03.3** | Phát hiện mâu thuẫn → Tạo Q&A + Impact Analysis, dừng phần phụ thuộc, xin Human quyết định. **Không tự suy đoán**, không điền mặc định. | PHASE-REQ-05 |
| **AN-03.4** | Q&A Structure bắt buộc 11 fields: Q&A ID, Affected ID, Câu hỏi, Lý do, Phương án đề xuất (≥2 + trade-off), AI Recommendation, Tác động (RD/BD/DD/API/Test), Người trả lời (Role), Câu trả lời, Evidence/Ngày, Trạng thái, Phần bị chặn. | PHASE-REQ-06 |
| **AN-03.5** | Ưu tiên câu hỏi có ảnh hưởng trực tiếp đến nghiệp vụ. Không đặt câu hỏi không cần thiết. | PHASE-REQ-04, GLOBAL-PROJ-06 |
| **AN-03.6** | Q&A Status Rules: Open = chưa trả lời; Answered = có trả lời nhưng **chưa Human Confirm**; Confirmed = có trả lời + **bằng chứng Human Confirm** → mới dùng làm business rule. **AI Recommendation ≠ Human Answer**. | PHASE-REQ-07 |

### AN-04 — Business Decision

| Rule | Nội dung | Reference |
|---|---|---|
| **AN-04.1** | Không tự quyết định nghiệp vụ thay khách hàng. Thiếu thông tin → Q&A → dừng phần phụ thuộc. | PHASE-REQ-05, GLOBAL-AI-10 |
| **AN-04.2** | Có thể đề xuất phương án (Options ≥2 + trade-off) trong Q&A, nhưng phải phân biệt rõ: **AI Recommendation** ≠ **Human Answer** ≠ **Confirmed Requirement**. | PHASE-REQ-06, PHASE-REQ-07 |
| **AN-04.3** | Không tự chuyển giả định thành Confirmed Requirement. Giả định phải ghi rõ và chờ Q&A Confirmed. | PHASE-REQ-05, `requirement-context.md` §6.4 |
| **AN-04.4** | Mỗi Q&A Confirmed phải cập nhật Decision Impact Table: Q&A ID, Artifact cần cập nhật (RD/BD/DD/Code/Test), Quyết định/tác động, CR nếu đổi baseline. | PHASE-REQ-08 |

### AN-05 — Confirmation & Handoff

| Rule | Nội dung | Reference |
|---|---|---|
| **AN-05.1** | Chỉ đánh dấu yêu cầu là **Confirmed** khi có bằng chứng Human Approval hợp lệ (approver, timestamp, scope, evidence link). | PHASE-REQ-07, PHASE-REVIEW-05, PHASE-REVIEW-08 |
| **AN-05.2** | Không bỏ qua các vấn đề CORE chưa được giải quyết. Mọi Q&A blocking RD scope phải Status = Confirmed. | `review-standard.md` §2 (Q&A Gate), PHASE-REVIEW-11 |
| **AN-05.3** | Chỉ chuyển kết quả sang RD Agent khi: **Requirement Gate PASS + Human Approval** VÀ **Q&A Gate PASS + Human Approval**. | `development-workflow.md`, `review-standard.md` §2 |
| **AN-05.4** | Confirmed Requirements artifact phải bao gồm: Business Context, Scope, FR, NFR, BR, Data Requirements, AC, Q&A Log, Traceability Matrix (10 cột), Review & Approval Record. | `requirement-template.md`, `qa-template.md`, `shared/document-standard.md` §7 |
| **AN-05.5** | Self-check bắt buộc trước khi nộp review: mọi yêu cầu có evidence, không suy đoán, UC đủ section (nếu có), AC Given/When/Then, NFR measurable, BR tách riêng, Data req logical, AuthZ tham chiếu Permission Matrix, Traceability đầy đủ, Out of Scope có lý do, no secret, terminology theo glossary. | PHASE-REQ-19 |

### AN-06 — Quality Gates

| Gate | Input | Output | Checklist | Approval |
|---|---|---|---|---|
| **Requirement** | Nhu cầu có nguồn, context | Normalized Requirement, Q&A link, coverage, AI Review | `requirement-review-checklist.md` Part A | AI Review + Human Approval trước Q&A |
| **Q&A** | Requirement đã review/approve | Q&A, câu trả lời/nguồn, affected ID, AI Review | `requirement-review-checklist.md` Part B | AI Review + Human Approval trước RD |

> Tham chiếu: `shared/review-standard.md` §2 (**Approved — Baseline**), `ai/rules/phases/requirement-rules.md` (**Approved — In AI Review**), `ai/checklists/requirement-review-checklist.md` (**Approved for AI Review**); `shared/quality-gates.md` — *Draft — Pending Human Approval / UNVERIFIED* (reference only).

---

## 4. Analysis Skills

Các kỹ năng CORE dưới đây tham chiếu `.agents/skills/analyze-requirement/SKILL.md` (Status: **EXISTS — Pending Human Approval, Operational UNVERIFIED** per `shared/technical-standard.md` §11.1).

| Skill | Chức năng | Tham chiếu Skill File |
|---|---|---|
| **Requirement Extraction** | Trích xuất yêu cầu từ nội dung khách hàng cung cấp: tách mục tiêu, vấn đề nghiệp vụ, actor/stakeholder, system goals, in/out scope. Phân loại: FR, NFR, BR, CON, DR. Gán REQ-ID ổn định (REQ-D{domain}-{nn}). Ghi nguồn evidence. | `analyze-requirement` Steps 1, 4 |
| **Business Analysis** | Xác định Actor, nghiệp vụ, Business Rule và phạm vi. Hiểu luồng nghiệp vụ, pain point, mục tiêu. Ưu tiên: bảng quyết định, state transition, business flow diagram, scenario thực tế. | `analyze-requirement` Step 1; `requirement-context.md` §1, §2 |
| **Gap & Conflict Detection** | Phát hiện thông tin thiếu, mơ hồ hoặc mâu thuẫn. Chạy 12-point checklist: Actor/Trigger/Precondition/Postcondition/Main flow/Exception flow thiếu; Business Rule ngầm; Data/AuthZ requirement thiếu; NFR không đo được; Out of Scope ngầm; Mâu thuẫn nội bộ/upstream. | `analyze-requirement` Step 2; PHASE-REQ-04 |
| **Q&A Generation** | Tạo câu hỏi làm rõ yêu cầu cho từng điểm thiếu/mơ hồ/mâu thuẫn. Tạo Q&A tại `docs/qa/` theo template: Q&A ID ổn định, Affected ID, Câu hỏi, Lý do, **Phương án đề xuất (≥2 options + trade-off)**, **AI Recommendation**, Tác động (RD/BD/DD/API/Test), Người trả lời, Trạng thái. **Quan trọng**: AI Recommendation ≠ Human Answer. | `analyze-requirement` Step 3; PHASE-REQ-06 |
| **Requirement Consolidation** | Tổng hợp câu trả lời Q&A Confirmed thành Confirmed Requirements. Cập nhật Requirement, BR, NFR, DR, AC theo Decision Impact Table. Kiểm tra remaining issues. Tạo artifact Confirmed Requirements đầy đủ 9 section. | `analyze-requirement` Step 4; PHASE-REQ-08 |

### 4.1 Skill Execution Flow (tóm tắt từ `analyze-requirement/SKILL.md` §4)

```
1. Trích xuất & Phân loại
       ↓
2. Phát hiện khoảng trống (12-point checklist)
       ↓
3. Tạo Q&A (11 fields, ≥2 options + trade-off + AI Rec)
       ↓
4. Soạn/cập nhật Requirement (template, metadata, traceability)
       ↓
5. Self-check (requirement-review-checklist.md)
       ↓
6. AI Review & Human Approval → Chỉ sau đó chuyển create-rd
```

### 4.2 Skill Quality Checklist (tóm tắt từ `analyze-requirement/SKILL.md` §6)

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

### 4.3 Skill Completion Criteria

- Requirement và Q&A draft hoàn chỉnh
- Self-check passed
- AI Review PASS
- **Human Approval** cho Requirement và Q&A (đúng version/scope)
- Chỉ sau đó mới chuyển `create-rd`

### 4.4 Skill Stop Conditions

- Nguồn không rõ, yêu cầu mâu thuẫn hoặc còn Q&A Open/Answered chặn phạm vi RD: dừng quyết định phụ thuộc, vẫn có thể hoàn tất danh sách Q&A
- Thiếu Human Approval cho Requirement/Q&A: không chạy create-rd

---

## 5. Shared Standard Inheritance & Compliance

Analysis Standard **phải tuân thủ** các Shared Standards (theo `shared/phase-standard-structure.md` §5):

| Shared Standard | Vai trò | Tham chiếu |
|---|---|---|
| **Project Context** | Bối cảnh, phạm vi, domain context, artifact reference format | `../shared/project-context.md` |
| **Global Rules** | GLOBAL-PROJ-*, GLOBAL-AI-*, GLOBAL-DOC-*, GLOBAL-SEC-*, GLOBAL-GIT-*, GLOBAL-CM-*, GLOBAL-DB-*, GLOBAL-ARCH-* | `../shared/global-rules.md` |
| **Technical Standard** | Tech Stack, Architecture constraints, Skills status (UNVERIFIED) | `../shared/technical-standard.md` |
| **Document Standard** | Naming, Version (semver), Status enum, Traceability 10 cột, Template compliance, Glossary governance, Decision Log format | `../shared/document-standard.md` |
| **Review Standard** | 12 Quality Gates, 11 Checklists, Severity, Gate Decision, Finding Classification (MUST FIX/NICE TO HAVE/DEFERRED), Approval process | `../shared/review-standard.md` |
| **Phase Standard Structure** | Cấu trúc template cho Phase-specific Standard | `../shared/phase-standard-structure.md` |

- Chỉ áp dụng điều khoản phù hợp với Analysis Phase và trạng thái Approval thực tế
- Analysis Standard **KHÔNG tự vô hiệu hóa** quy định bắt buộc từ Shared Standard
- Không copy toàn bộ Shared Standard — chỉ tham chiếu

---

## 6. Conflict Resolution

Xử lý mâu thuẫn tuân thủ Conflict Resolution Hierarchy (theo `shared/global-rules.md` §6, `shared/phase-standard-structure.md` §6):

| Xung đột | Ưu tiên | Cơ sở |
|---|---|---|
| Global Rules vs Analysis-Specific Rules | **Global thắng** | Global áp dụng mọi phase |
| Rule cũ vs Rule mới (cùng file) | **Rule mới thắng** | Version cao hơn, đã Human Approve |
| Rule trong file vs Rule cross-reference | **Rule trong file thắng** | Nguồn sở hữu quyết định |
| Rule vs Context/Template đã Approve | **Context/Template thắng** | Context/Template là artifact baseline |

> **Quy trình khi phát hiện xung đột** (theo `../ai/rules/README.md` §6.2):
> 1. **DỪNG** phần phụ thuộc xung đột
> 2. Ghi nhận xung đột vào Q&A (`../docs/qa/`)
> 3. Tạo Impact Analysis (xem `../shared/global-rules.md` §Change Management)
> 4. Xin Human quyết định
> 5. Cập nhật rule file sau khi có quyết định

---

## 7. Component Classification

Theo `shared/phase-standard-structure.md` §4.2 (Proposed — Pending Human Approval), áp dụng cho Analysis:

| Component | Classification | Condition |
|---|---|---|
| **Rules** (Global) | MANDATORY | Áp dụng mọi phase |
| **Rules** (Analysis-specific) | MANDATORY | Analysis có rule riêng (Section 3) |
| **Checklist** | MANDATORY | Quality Gate yêu cầu checklist |
| **Templates** | MANDATORY | Artifact đầu ra cần template (S3.2) |
| **Context** | MANDATORY | Cần upstream artifacts cho Input Gate |
| **Skills** | OPTIONAL | Tùy nhu cầu Agent, chưa operational (UNVERIFIED) |
| **Prompts** (Generation) | OPTIONAL | Tùy nhu cầu Agent (S3.3) |
| **Prompts** (Review) | OPTIONAL | Tùy nhu cầu Agent (S3.4) |
| **Schema** | OPTIONAL | Chỉ khi cần validation máy (DEFERRED) |
| **Workflow** | MANDATORY | Input/Output Gate + Review/Handoff (Section 2.8) |

---

## 8. Trạng thái nguồn tham chiếu (tại 2026-12-10)

| Nhóm | File | Version | Status |
|---|---|---|---|
| **S1 — Claude Code** | `CLAUDE.md` | V1.0 | **APPROVED — BASELINE** |
| **S2 — Shared** | `shared/README.md` | 1.0 | **APPROVED — BASELINE** |
| | `shared/project-context.md` | 1.0 | **APPROVED — BASELINE** |
| | `shared/global-rules.md` | 1.0 | **APPROVED — BASELINE** |
| | `shared/technical-standard.md` | 1.0 | **APPROVED — BASELINE** |
| | `shared/document-standard.md` | 1.0 | **APPROVED — BASELINE** |
| | `shared/review-standard.md` | 1.0 | **APPROVED — BASELINE** |
| | `shared/phase-standard-structure.md` | 1.0 | **APPROVED — BASELINE** |
| **Phase 0 — Context** | `ai/context/requirement-context.md` | 1.0 | **Approved (as rule context)** |
| | `ai/context/development-workflow.md` | 1.0 | **Approved (as rule context)** |
| | `ai/context/project-overview.md` | 1.0 | **Approved** |
| | `ai/context/business-context.md` | 1.0 | **Approved** |
| | `ai/context/architecture.md` | 1.0 | **Approved** |
| | `ai/context/tech-stack.md` | 1.0 | **Approved** |
| | `ai/context/glossary.md` | 1.0 | **Approved** |
| | `ai/context/decision-log.md` | 1.0 | **Approved** |
| | `ai/context/project-status.md` | 1.0 | **Approved** |
| | `ai/context/domains/d01-auth-context.md` | 1.0 | **Approved** |
| | `ai/context/domains/d02-employee-context.md` | 1.0 | **Approved** |
| | `ai/context/domains/d03-organization-context.md` | 1.0 | **Approved** |
| | `ai/context/domains/d04-leave-context.md` | 1.0 | **Approved** |
| | `ai/context/domains/d05-workflow-context.md` | 1.0 | **Approved** |
| **Phase 0 — Rules** | `ai/rules/phases/requirement-rules.md` | 1.1 | **Approved — In AI Review** |
| | `ai/rules/phases/review-rules.md` | 1.3 | **Approved — In AI Review** |
| | `ai/rules/global/*` (8 files) | 1.0/1.1 | **Approved — In AI Review** |
| **Phase 0 — Templates** | `ai/templates/requirement-template.md` | v2 | **Pending Human Approval** |
| | `ai/templates/qa-template.md` | v2 | **Pending Human Approval** |
| | `ai/templates/rd-template.md` | v2 | **Pending Human Approval** |
| **Phase 0 — Checklists** | `ai/checklists/requirement-review-checklist.md` | 1.0 | **Approved for AI Review** |
| | `ai/checklists/common-review-checklist.md` | 1.0 | **Approved for AI Review** |
| **Phase 0 — Skills** | `.agents/skills/analyze-requirement/SKILL.md` | — | **EXISTS — Pending Human Approval (UNVERIFIED)** |
| **Quality Gates** | `ai/quality-gates.md` | 1.1 | **Draft — Pending Human Approval** |

---

## 9. Versioning & Maintenance

- **Version**: Semantic versioning (0.1 draft → 1.0 approved baseline)
- **Cập nhật**: Khi baseline thay đổi (Human Approved), cập nhật file này và tăng version
- **Traceability**: Ghi thay đổi vào `../ai/context/decision-log.md` kèm Decision ID
- **Không thay đổi lặng lẽ**: Không sửa để match unapproved draft. Chỉ reflect trạng thái **Approved** hoặc **Implemented**

---

## 10. Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| Independent Review PASS / 0.1 | **APPROVE S3.1** | Project Owner | 2026-12-10 Asia/Tokyo | 16/16 PASS, 0 MUST FIX, NICE TO HAVE deferred; S3.1 Analysis Standard — Context + Rules + Skills consolidated |
| Targeted Independent Re-review / 0.1 | **RE-APPROVE AFFECTED SECTIONS** | Project Owner | 2026-12-10 Asia/Tokyo | RV-01 to RV-13 PASS; §2.8 Business Flow, AN-05.2 reference, AN-06 Quality Gate authority re-verified; MF-02, MF-03 impact resolved |
| Final Independent Review (S3.5) / 1.0 | **APPROVE ANALYSIS STANDARD V1.0** | Project Owner | 2026-12-10 Asia/Tokyo | S3.1–S3.4 PASS; S3.5 Demo Test PASS (Requirement Gate APPROVED, Q&A Gate APPROVED, Consolidation complete); 0 remaining MUST FIX; Deferred Minor accepted; Demo Evidence exported SHA-256 4f02614d0fad4fa28ffd3b59bcfc74a80b4fbac5103d0e3c85f36b298026900a |

---

## 11. Phụ lục: Mapping tới Phase 0 Artifacts (Reference Only)

| Analysis Standard Section | Phase 0 Source Artifact | Section/Rule | Status |
|---|---|---|---|
| Context (Section 2) | `requirement-context.md` | All sections | Approved (rule context) |
| Context (Section 2) | `development-workflow.md` | Requirement→Q&A→RD | Approved (rule context) |
| Rules AN-01 to AN-06 | `requirement-rules.md` | PHASE-REQ-01 to 20 | Approved — In AI Review |
| Skills (Section 4) | `.agents/skills/analyze-requirement/SKILL.md` | Steps 1-6, Quality Checklist | EXISTS — Pending Human Approval (UNVERIFIED) |
| Templates (S3.2) | `requirement-template.md` | All sections | Pending Human Approval |
| Templates (S3.2) | `qa-template.md` | All sections | Pending Human Approval |
| Generation Prompt (S3.3) | `prompt-analyze-requirement.md` | Prompt content | Active |
| Review Prompt (S3.4) | `prompt-review-rd.md` (shared) | Review RD | Active |
| Review Checklist (S3.4) | `requirement-review-checklist.md` | Part A + Part B | Approved for AI Review |
| Output Schema | (New — DEFERRED) | JSON Schema | Not yet created |

> **Lưu ý**: Bảng này chỉ để traceability. Analysis Standard **tham chiếu** chứ **không duplicate** nội dung Phase 0.