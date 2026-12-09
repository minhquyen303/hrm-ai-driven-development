# HRM — Shared Standard V1.0

| Metadata | Giá trị |
| --- | --- |
| Document ID | HRM-SHARED-STD |
| Version | 1.0 |
| Status | **Approved — Baseline** |
| Source | Phase S2 — Shared Standard Build Plan (Approved 2026-12-09 Asia/Tokyo) |
| Related Documents | [CLAUDE.md](../CLAUDE.md), [AGENTS.md](../AGENTS.md), [Project Context](project-context.md), [Global Rules](global-rules.md), [Technical Standard](technical-standard.md), [Document Standard](document-standard.md), [Review Standard](review-standard.md), [Phase Standard Structure](phase-standard-structure.md) |
| Domain / Owner | Governance HRM / Project Owner |

---

## 1. Mục đích

Bộ **Shared Standard** là chuẩn dùng chung cho **Claude Code, Codex và các AI Agent** làm việc trên dự án HRM. Cung cấp nền tảng cơ bản, phổ biến, đủ sử dụng (Core First) — cải tiến dần trong phát triển thực tế (Continuous Improvement).

Shared Standard **không thay thế** Phase-specific Standard, Rule, Skill, Template, Checklist hay Prompt của từng công đoạn. Nó là **common foundation** tham chiếu.

---

## 2. Cấu trúc Shared Standard

| File | Nội dung | Nguồn chính |
| --- | --- | --- |
| `project-context.md` | Project Context: overview, business, architecture, tech-stack, glossary, decision-log, project-status, domain contexts | `ai/context/` (14 files) |
| `global-rules.md` | Global Rules: project, AI governance, architecture, security, git, change management, database, documentation, development workflow | `ai/rules/global/` (8 files) + `ai/rules/README.md` + `ai/context/development-workflow.md` |
| `technical-standard.md` | Technical Standard: Architecture, FE/BE Stack, Database, API, Security, Coding Convention, CI/CD, Testing | `ai/rules/global/*`, `ai/rules/phases/*`, `ai/context/tech-stack.md`, `AGENTS.md`, `CI-CD-FOUNDATION-REPORT.md` |
| `document-standard.md` | Document Standard: Document ID, Version (semver), Status enum, Traceability Matrix (11 cols), Naming Convention, Template Compliance, Glossary Governance, Decision Log Format | `ai/rules/global/documentation-rules.md`, `ai/templates/*`, `ai/checklists/README.md`, `ai/context/glossary.md`, `ai/context/decision-log.md` |
| `review-standard.md` | Review Standard: 12 Quality Gates, 11 Checklists, Severity Definitions, Gate Decision Rules, Review↔Prompt↔Skill↔Checklist Mapping (Skills: NOT IMPLEMENTED) | `ai/quality-gates.md` (Draft), `ai/checklists/*`, `ai/rules/phases/review-rules.md`, `ai/prompts/review/*`, `ai/templates/review-*.md` |
| `phase-standard-structure.md` | Phase-specific Standard Structure: template cấu trúc cho 8 phases (Requirement, QA, RD, BD, DD, Code, Test, Deployment) | `ai/context/development-workflow.md`, `ai/rules/phases/*`, `ai/checklists/*`, `ai/templates/*` | ✅ Created |

---

## 3. Nguyên tắc xây dựng

| Nguyên tắc | Áp dụng |
| --- | --- |
| **Core First** | Chỉ đưa nội dung thực sự dùng chung, phổ biến, đủ dùng |
| **Continuous Improvement** | Baseline v1.0; cải tiến qua Independent Review và phát triển thực tế |
| **Reference, Don't Duplicate** | Sử dụng đường dẫn tham chiếu (`../ai/context/...`, `../ai/rules/...`) thay vì copy nội dung |
| **Preserve Baseline** | Không thay đổi file nguồn Phase 0/0.5A đã Approved |
| **Status Transparency** | Ghi rõ trạng thái nguồn: Approved / In AI Review / Draft / Pending Human Approval |
| **No Overengineering** | Không tạo file thừa, không symlink, cấu trúc phẳng |

---

## 4. Trạng thái nguồn tham chiếu (tại 2026-12-09)

| Nhóm | File | Version | Status |
| --- | --- | --- | --- |
| **Context** | 14 files in `ai/context/` | 1.0 | 13 **Approved**, 1 Draft (`design-principles.md`) |
| **Global Rules** | 8 files in `ai/rules/global/` | 1.0/1.1 | **Approved — In AI Review** |
| **Rules README** | `ai/rules/README.md` | 1.1 | **Approved — In AI Review** |
| **Dev Workflow** | `ai/context/development-workflow.md` | 1.0 | **Approved (as rule context)** |
| **Quality Gates** | `ai/quality-gates.md` | 1.1 | **Draft — Pending Human Approval** |
| **Checklists** | 11 files in `ai/checklists/` (+ README) | 1.0 | **Approved for AI Review** |
| **Templates** | 15+ files in `ai/templates/` | Various | **Pending Human Approval** |
| **Skills** | `.agents/skills/` | — | **EXISTS — Pending Human Approval** (15 SKILL.md files verified per S2.4) |
| **Tech Stack** | `ai/context/tech-stack.md` | 1.0 | **Approved** |
| **CI/CD Report** | `CI-CD-FOUNDATION-REPORT.md` | V1.0 | **Completed** |
| **Claude Code CORE** | `CLAUDE.md` | V1.0 | **APPROVED** |
| **Codex Instructions** | `AGENTS.md` | V1.0 | **Active** |

---

## 5. Phân loại Standard

| Loại | Phạm vi | Ví dụ |
| --- | --- | --- |
| **Shared Standard (này)** | Dùng chung cho tất cả AI Agent | Context, Rules, Technical, Document, Review, Phase Structure |
| **Agent-specific Standard** | Riêng từng agent | `CLAUDE.md` (Claude Code CC-01–CC-08), `AGENTS.md` (Codex) |
| **Phase-specific Standard** | Riêng từng công đoạn SDLC | Rules/phases/*, Checklists/*, Templates/*, Skills/*, Prompts/* |

---

## 6. Sử dụng

### Cho AI Agent mới
1. Đọc `project-context.md` → hiểu dự án
2. Đọc `global-rules.md` → tuân thủ quy tắc chung
3. Đọc `technical-standard.md` → hiểu stack, convention
4. Đọc `document-standard.md` → tạo artifact đúng format
5. Đọc `review-standard.md` → hiểu gate, checklist, severity
6. Đọc `phase-standard-structure.md` → biết cấu trúc từng phase
7. Đọc Agent-specific standard (`CLAUDE.md` hoặc `AGENTS.md`)

### Cho Phase-specific work
- Tham chiếu `phase-standard-structure.md` để biết file nào áp dụng cho phase hiện tại
- Dùng Rules/Checklists/Templates/Skills/Prompts của phase đó (ở `ai/...`)

---

## 7. Maintenance

| Hoạt động | Tần suất | Trách nhiệm |
| --- | --- | --- |
| Cập nhật khi baseline thay đổi | Mỗi thay đổi approved | Project Owner / AI Assistant |
| Independent Review | Trước Human Approval | Independent Reviewer |
| Human Approval Gate | Sau AI Review PASS | Project Owner |
| Version bump | Chỉ khi Human Approve | Theo `global-rules.md` (change management) |

---

## 7.1. S2 Implementation Plan (S2.2–S2.7)

| Step | Objective | Scope | Deliverables |
|---|---|---|---|
| **S2.2** | Project Context Consolidation | 14 context files → `project-context.md` | Updated `project-context.md` with verified refs |
| **S2.3** | Global Rules Consolidation | 8 global rules + README + workflow → `global-rules.md` | Updated `global-rules.md` with verified refs |
| **S2.4** | Technical Standard Consolidation | Arch, Stack, DB, API, Security, Code, CI/CD, Test → `technical-standard.md` | Updated `technical-standard.md` with verified refs |
| **S2.5** | Document Standard Consolidation | ID format, Versioning, Status, Naming, Traceability, Templates, Glossary, Decision Log → `document-standard.md` | Updated `document-standard.md` with verified refs |
| **S2.6** | Review Standard Consolidation | 12 Gates, 11 Checklists, Severity, Gate Rules, Mapping → `review-standard.md` | Updated `review-standard.md` with verified refs |
| **S2.7** | Phase Standard Structure | 8 phases template + cross-cutting + gate flow → `phase-standard-structure.md` | Updated `phase-standard-structure.md` with verified refs |

> **Note**: Mỗi step S2.x bao gồm: đọc nguồn → verify links/status → cập nhật shared file → creator validation. Independent Review và Human Approval thực hiện **sau S2.7** cho toàn bộ Shared Standard.

---

## 8. Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
| --- | --- | --- | --- | --- |
| REVIEW-S2.3-SHARED-GLOBAL-RULES-MF01 / 0.1 | **APPROVE S2.3** | Project Owner | 2026-12-10 Asia/Tokyo | Independent Re-review PASS — MF-01 fully resolved; Conflict Resolution & Exception Process consistent; no regression; baseline protected |
| REVIEW-S2.4-TECH-STD-MF01-MF02 / 0.1 | **APPROVE S2.4** | Project Owner | 2026-12-10 Asia/Tokyo | Independent Re-review PASS — MF-01 & MF-02 fully resolved; Technology Stack matches tech-stack.md v1.0; Skills Inventory accurate (15 SKILL.md files verified) |
| Independent Review S2.2 / 0.1 | **PASS** | Independent Reviewer | 2026-12-10 Asia/Tokyo | 13/13 items PASS; Remaining MUST FIX: None; NICE TO HAVE: 3 items |
| Independent Re-review S2.5 / 0.1 | **PASS** | Independent Reviewer | 2026-12-10 Asia/Tokyo | MF-01, MF-02, MF-03 resolved; Overall PASS; Handoff: READY FOR HUMAN APPROVAL |
| Independent Re-review S2.6 / 0.1 | **APPROVE S2.6** | Project Owner | 2026-12-10 Asia/Tokyo | All 5 MUST FIX verified resolved; UNVERIFIED added, Finding Classification added, Skills Status aligned with S2.4; Baseline protected; Ready for Human Approval |
| Independent Re-review S2.7 / 0.1 | **APPROVE S2.7** | Project Owner | 2026-12-10 Asia/Tokyo | All 8 MUST FIX verified resolved; Targeted Fix for MF-04 & MF-07 consistent with S2.3/S2.5; Baseline protected; Ready for Human Approval |
| Independent Re-review S2.8 / 1.0 | **PASS** | Independent Reviewer | 2026-12-10 Asia/Tokyo | 22/22 criteria PASS; 0 MUST FIX; 8 NICE TO HAVE deferred; S3 Ready |
| Human Approval S2.2 | **APPROVE S2.2** | Project Owner | 2026-12-10 Asia/Tokyo | User approval message in this conversation |
| Human Approval S2.3 | **APPROVE S2.3** | Project Owner | 2026-12-10 Asia/Tokyo | Recorded in global-rules.md |
| Human Approval S2.4 | **APPROVE S2.4** | Project Owner | 2026-12-10 Asia/Tokyo | Recorded in technical-standard.md |
| Human Approval S2.5 | **APPROVE S2.5** | Project Owner | 2026-12-10 Asia/Tokyo | User approval message in this conversation |
| Human Approval S2.6 | **APPROVE S2.6** | Project Owner | 2026-12-10 Asia/Tokyo | Recorded in review-standard.md |
| Human Approval S2.7 | **APPROVE S2.7** | Project Owner | 2026-12-10 Asia/Tokyo | Recorded in phase-standard-structure.md |
| **Human Approval S2.8 — SHARED STANDARD V1.0** | **APPROVE SHARED STANDARD V1.0** | Project Owner | 2026-12-10 Asia/Tokyo | Final Human Approval — All 22 criteria PASS; Version promoted to 1.0; Baseline established |

---

**Trạng thái**: **APPROVED — BASELINE** — Shared Standard V1.0; All S2.1–S2.8 Independent Reviews PASS; All S2.2–S2.8 Human Approvals RECORDED; Phase S2 Completed.