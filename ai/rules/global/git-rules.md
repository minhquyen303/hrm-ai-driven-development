# Git Rules — HRM

| Metadata | Giá trị |
|---|---|
| Document ID | GLOBAL-GIT |
| Version | 1.1 |
| Status | **Approved — In AI Review** |
| Related Documents | `ai/rules/README.md`, `ai/rules/global/project-rules.md`, `ai/rules/global/change-management-rules.md`, `ai/rules/phases/deployment-rules.md`, `.github/workflows/` (future), `ai/context/decision-log.md` |

---

## Mục đích

Định nghĩa quy tắc Git/GitHub: workflow, commit convention, branch strategy, PR process, CI/CD integration, release gates.

---

## Rules

| Rule ID | Rule | Level | Reason | Verification Method |
|---|---|---|---|---|
| GLOBAL-GIT-01 | **Kiểm tra status/diff trước khi sửa**: `git status`, `git diff` trước và sau khi edit. Giữ nguyên thay đổi có sẵn của user (uncommitted). Không xóa/khôi phục file không thuộc task. | MUST | Avoid unintended changes; git-rules.md (old) | Git status clean before/after task; no unrelated file modified |
| GLOBAL-GIT-02 | **Không tự ý commit, push, merge, deploy**: Chỉ thực hiện khi user chỉ thị rõ hành động và phạm vi (ví dụ: "commit file X với message Y", "push branch Z"). Không suy từ "code xong", "review xong", "approval artifact". | MUST | Human control; git-rules.md (old) | Git history: commit author = user hoặc có explicit instruction |
| GLOBAL-GIT-03 | **Không force push, reset hard, rewrite history, xóa branch** khi chưa có chỉ thị rõ ràng. Trước thao tác có rủi ro mất dữ liệu, xác minh target và ảnh hưởng. | MUST | Data safety; git-rules.md (old) | Git reflog: no force push/reset without instruction |
| GLOBAL-GIT-04 | **Tạo thay đổi tập trung (focused changes)**: Mỗi commit/PR giải quyết một vấn đề/task. Không gộp refactor không liên quan, formatting, dependency upgrade vào business change. | MUST | Reviewability; git-rules.md (old) | Commit/PR scope: single task, related files only |
| GLOBAL-GIT-05 | **Branch Strategy & Commit Convention (Proposal — Pending Human Decision)**: Đề xuất: `main` (protected), `feature/{task-id}`, `fix/{issue-id}`, `release/{version}`. Commit: Conventional Commits (`feat:`, `fix:`, `docs:`, `refactor:`, `test:`, `chore:`) + scope. **Chờ Human Decision mới enforce**. Trước khi Human Decision: tuân thủ convention tốt nhất có thể, không tự tạo convention mới. | SHOULD | Convention need agreement; git-rules.md (old) §9 | Branch/commit follows convention AFTER Human approval; pre-decision: best effort compliance |
| GLOBAL-GIT-06 | **PR Preparation**: Khi user yêu cầu chuẩn bị PR, nêu: vấn đề, hành vi sau thay đổi, traceability (Requirement→Code→Test), kiểm chứng (build/test command, result), rủi ro, approval còn thiếu. Không tự đánh dấu Approved thay reviewer. | MUST | PR quality; git-rules.md (old) §8 | PR description has all 6 sections |
| GLOBAL-GIT-07 | **GitHub Actions Changes**: Thay đổi workflow phải review: lệnh thực thi, secrets sử dụng, permissions, khả năng tự kích hoạt deployment. CI/CD **không được bypass Human Approval** cho deployment. | MUST | Deployment safety; git-rules.md (old) §10; deployment-rules.md | Workflow YAML review: no auto-deploy without approval gate |
| GLOBAL-GIT-08 | **Release Process**: Release cần: đầu vào đã duyệt (build artifact, test result), Impact Analysis, migration plan (nếu có), kiểm chứng (smoke test), rollback plan. Việc tạo/sửa pipeline **không cấp quyền** chạy release. | MUST | Release gate; git-rules.md (old) §11; deployment-rules.md | Release checklist complete before deploy |
| GLOBAL-GIT-09a | **Protected Branches — Configuration**: `main` branch protected: require PR review, status checks pass, no force push. Chỉ merge sau Human Approve PR. Configuration này **độc lập** với branch strategy decision. | MUST | Branch integrity; standard practice | Branch protection rules configured in GitHub |
| GLOBAL-GIT-09b | **Branch Strategy Dependency**: Branch naming convention (`feature/`, `fix/`, `release/`) và commit convention phụ thuộc vào **GLOBAL-GIT-05 Human Decision**. Trước khi có decision: dùng convention phổ biến, không enforce format cụ thể. | SHOULD | Consistency with strategy; git-rules.md (old) §9 | Branch/commit convention aligns with GLOBAL-GIT-05 decision |
| GLOBAL-GIT-10 | **Tagging**: Release tag format `v{major}.{minor}.{patch}` (semver). Tag chỉ tạo sau Human Approve release. Tag message link đến release note, artifact version, approval record. | MUST | Traceability; release management | Git tag exists for each release; tag message has required info |

---

## Exceptions

| Exception ID | Rule ID | Lý do | Phạm vi | Thời hạn | Approver / Ngày | Status |
|---|---|---|---|---|---|---|
| (none) | — | — | — | — | — | — |

---

## Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-GLOBAL-GIT v1.0 / Draft 2026-12-06 | **APPROVE RULES FOR REVIEW** | minhquyen3031994 | 2026-12-06 14:30 UTC+7 | Approved for AI Review with 15 other rule files |
| REVIEW-GLOBAL-GIT v1.1 / Fix FIND-RULES-001, 002 | **FIX APPLIED** | AI Reviewer | 2026-12-06 15:30 UTC+7 | GLOBAL-GIT-05: Level SHOULD pending decision; GLOBAL-GIT-09 split to 09a (MUST) + 09b (SHOULD) |

> **Versioning per** `change-management-rules.md` GLOBAL-CM-10: Version chỉ tăng khi có Human Approve. AI Review PASS ≠ version bump.