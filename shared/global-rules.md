# HRM — Shared Global Rules (CORE)

| Metadata | Giá trị |
| --- | --- |
| Document ID | HRM-SHARED-GRULES |
| Version | 1.0 |
| Status | **Approved — Baseline** |
| Source | `ai/rules/global/` (8 files) + `ai/rules/README.md` + `ai/context/development-workflow.md` |
| Related Documents | [Project Context](project-context.md), [Technical Standard](technical-standard.md), [Review Standard](review-standard.md), [CLAUDE.md](../CLAUDE.md), [AGENTS.md](../AGENTS.md) |

---

## 1. Mục đích

File này là **entry point CORE** cho Global Rules dùng chung — áp dụng cho **TOÀN BỘ dự án, mọi phase, mọi AI Agent**.

**Chỉ liệt kê tham chiếu** đến 8 global rule files + rules README + development workflow. **Không duplicate** nội dung rule chi tiết.

---

## 2. Phân biệt phạm vi: HRM Product vs AI Agent SDLC Support

| Phạm vi | Mô tả | Gobernance |
| --- | --- | --- |
| **HRM Product Scope** | 5 Domain nghiệp vụ: D01 Auth, D02 Employee, D03 Organization, D04 Leave, D05 Workflow. Out of Scope: Attendance, Payroll, Recruitment, Performance, AI Agent, Advanced Auth, Complex Workflow, Real Data. | `../ai/rules/global/project-rules.md` (GLOBAL-PROJ-01, 02) |
| **AI Agent SDLC Support Scope** | Hỗ trợ toàn bộ vòng đời SDLC: Requirement → QA → RD → BD → DD → Code → Test → Deployment. Bao gồm: Rules, Context, Templates, Checklists, Skills, Prompts, Quality Gates, Traceability, Approval Gates. | `../ai/rules/global/ai-governance-rules.md`, `../ai/rules/global/project-rules.md` (GLOBAL-PROJ-06, 07, 08, 10, 12) |

> **Quy tắc**: Global Rules này quản lý **cả hai phạm vi**. AI Agent phải tuân thủ HRM Product Scope khi tạo artifact nghiệp vụ, và tuân thủ AI Agent SDLC Support Scope khi thực hiện quy trình SDLC.

---

## 3. Danh mục Global Rules (8 files + README + Workflow)

| File | Document ID | Version | Status | Mô tả tóm tắt |
| --- | --- | --- | --- | --- |
| `../ai/rules/global/project-rules.md` | GLOBAL-PROJ | 1.0 | **Approved — In AI Review** | 14 rules: product scope, architecture baseline, data policy, quality level, change control, phase gates, traceability, status labels, approval, safety, reporting |
| `../ai/rules/global/ai-governance-rules.md` | GLOBAL-AI-GOV | 1.3 | **Approved — Baseline** | 25 rules: context reading, no guessing, info classification, no silent changes, tech decisions, no fake evidence, self-approval ban, gate control, dangerous commands, conflict resolution, data sovereignty, spec-driven, template usage, decision traceability, review quality, execution timebox (180s), meaningful progress, early loop detection, blocker report, stop/recovery, long-running exceptions, enforcement, blocker lifecycle, mandatory stop, integration/verification |
| `../ai/rules/global/architecture-rules.md` | GLOBAL-ARCH | 1.1 | **Approved — In AI Review** | Modular Monolith, REST API, OpenAPI 3.0, PostgreSQL + Flyway, Spring Security + JWT + RBAC + Data Scope, Docker Compose → AWS |
| `../ai/rules/global/security-rules.md` | GLOBAL-SEC | 1.1 | **Approved — In AI Review** | Secrets management, PII protection, encryption, authZ, data scope, audit logging |
| `../ai/rules/global/git-rules.md` | GLOBAL-GIT | 1.1 | **Approved — In AI Review** | Branch strategy, commit message, PR, merge, CI/CD integration |
| `../ai/rules/global/change-management-rules.md` | GLOBAL-CM | 1.1 | **Approved — In AI Review** | CR template, impact analysis, approval flow, baseline protection |
| `../ai/rules/global/database-rules.md` | GLOBAL-DB | 1.0 | **Approved — In AI Review** | Flyway, naming, migration, seeding, constraints |
| `../ai/rules/global/documentation-rules.md` | GLOBAL-DOC | 1.1 | **Approved — In AI Review** | Template usage, metadata, status labels, traceability, glossary compliance |
| `../ai/rules/README.md` | HRM-RULES-README | 1.1 | **Approved — In AI Review** | Entry point: global vs phase-specific, versioning, conflict resolution, exception process |
| `../ai/context/development-workflow.md` | CTX-DEV-WORKFLOW | 1.0 | **Approved (as rule context)** | SDLC phase flow, input/output, gate, handoff rules |

---

## 4. Khi nào dùng Global Rules vs Phase-Specific Rules

| Loại Rules | Phạm vi | Ví dụ nhiệm vụ |
| --- | --- | --- |
| **Global Rules** | Bắt buộc tuân thủ ở **MỌI** công đoạn, mọi artifact, mọi decision | Kiến trúc, bảo mật, Git, quản lý thay đổi, AI governance, tài liệu, database |
| **Phase-Specific Rules** | Bắt buộc tuân thủ **CHỈ** khi thực hiện công đoạn đó | Requirement analysis, RD creation, BD design, DD design, Code, Test, Deployment, Review |

> **Quy tắc**: Luôn đọc **Global Rules** trước. Sau đó đọc **Phase-Specific Rules** của công đoạn đang làm. Phase-Specific Rules **không được** vô hiệu hóa Global Rules.

---

## 5. Thứ tự đọc Rules (Mandatory)

```
1. ../ai/rules/README.md                          ← Entry point
2. ../ai/rules/global/project-rules.md            ← GLOBAL-PROJ-01 to 14
3. ../ai/rules/global/ai-governance-rules.md      ← GLOBAL-AI-01 to 25
4. ../ai/rules/global/documentation-rules.md      ← GLOBAL-DOC-01 to NN
5. ../ai/rules/global/architecture-rules.md       ← GLOBAL-ARCH-01 to NN
6. ../ai/rules/global/security-rules.md           ← GLOBAL-SEC-01 to NN
7. ../ai/rules/global/git-rules.md                ← GLOBAL-GIT-01 to NN
8. ../ai/rules/global/change-management-rules.md  ← GLOBAL-CM-01 to NN
9. ../ai/rules/global/database-rules.md           ← GLOBAL-DB-01 to NN
10. ../ai/context/development-workflow.md         ← SDLC flow, gates, handoff
11. ../ai/rules/phases/<phase-specific-rules.md>  ← Theo công đoạn đang làm
```

---

## 6. Xử lý xung đột Rules (Conflict Resolution Hierarchy)

Thứ tự ưu tiên từ cao xuống thấp, **theo đúng** `../ai/rules/README.md §6.1`.

| Xung đột | Ưu tiên | Cơ sở |
| --- | --- | --- |
| **Global Rules vs Phase-Specific Rules** | **Global thắng** | Global áp dụng mọi phase |
| **Rule cũ vs Rule mới (cùng file)** | **Rule mới thắng** | Version cao hơn, đã Human Approve |
| **Rule trong file vs Rule cross-reference** | **Rule trong file thắng** | Nguồn sở hữu (owner) quyết định |
| **Rule vs Context/Template đã Approve** | **Context/Template thắng** | Context/Template là artifact baseline |

> **Quy trình khi phát hiện xung đột** (theo `../ai/rules/README.md §6.2`):
> 1. **DỪNG** phần phụ thuộc xung đột
> 2. Ghi nhận xung đột vào Q&A (`../docs/qa/`)
> 3. Tạo Impact Analysis (xem `../ai/rules/global/change-management-rules.md`)
> 4. Xin Human quyết định (Approve rule nào / sửa rule nào / exception)
> 5. Cập nhật rule file liên quan sau khi có quyết định
>
> **Cấm**: Không tự quyết định nới lỏng gate hoặc bỏ qua rule vì xung đột. Không tự chọn interpret nào "hợp lý" (xem GLOBAL-AI-10).

---

## 7. Exception Process

| Bước | Hành động | Evidence yêu cầu |
| --- | --- | --- |
| 1 | Tạo Exception Request tại `../ai/rules/exceptions/` | Rule ID, lý do, phạm vi, thời hạn, risk mitigation |
| 2 | AI Reviewer review exception request | Finding: Accept / Reject / Need More Info |
| 3 | Human Approver (Project Owner / Tech Lead) quyết định | Approver, timestamp, scope, conditions |
| 4 | Ghi exception vào rule file (section Exceptions) | Exception ID, rule ID, status, expiry date |
| 5 | Theo dõi và review lại trước expiry | Không tự động renew |

> **Reference**: Exception process defined in `../ai/rules/README.md §7`. Exception requires Human Approval per rule file's Exception section format.

---

## 8. Trạng thái Baseline (tại 2026-12-09)

| File | Version | Status | Last Human Approval |
| --- | --- | --- | --- |
| project-rules.md | 1.0 | **Approved — In AI Review** | 2026-12-06 UTC+7 |
| ai-governance-rules.md | 1.3 | **Approved — Baseline** | 2026-12-07 UTC+7 |
| architecture-rules.md | 1.1 | **Approved — In AI Review** | 2026-12-06 UTC+7 |
| security-rules.md | 1.1 | **Approved — In AI Review** | 2026-12-06 UTC+7 |
| git-rules.md | 1.1 | **Approved — In AI Review** | 2026-12-06 UTC+7 |
| change-management-rules.md | 1.1 | **Approved — In AI Review** | 2026-12-06 UTC+7 |
| database-rules.md | 1.0 | **Approved — In AI Review** | 2026-12-06 UTC+7 |
| documentation-rules.md | 1.1 | **Approved — In AI Review** | 2026-12-06 UTC+7 |
| rules README.md | 1.1 | **Approved — In AI Review** | 2026-12-06 UTC+7 |
| development-workflow.md | 1.0 | **Approved (as rule context)** | 2026-12-06 UTC+7 |

---

## 9. Maintenance

- **Cập nhật**: Khi artifact baseline thay đổi, cập nhật rule file liên quan và tăng version.
- **Traceability**: Mọi thay đổi rule phải ghi Decision ID vào `../ai/context/decision-log.md`.
- **Không thay đổi lặng lẽ**: Không sửa rule để match unapproved draft. Chỉ reflect trạng thái Approved/Implemented.
- **Review định kỳ**: Mỗi sprint review rule relevance, merge duplicate, remove obsolete.

---

## 10. Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
| --- | --- | --- | --- | --- |
| REVIEW-S2.3-SHARED-GLOBAL-RULES-MF01 / 0.1 | **APPROVE S2.3** | Project Owner | 2026-12-10 Asia/Tokyo | Independent Re-review PASS — MF-01 fully resolved; Conflict Resolution & Exception Process consistent with source; no regression; baseline protected |