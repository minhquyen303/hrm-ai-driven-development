# HRM Rules — AI-Driven SDLC Rule Set

| Metadata | Giá trị |
|---|---|
| Document ID | HRM-RULES-README |
| Version | 1.1 |
| Status | **Approved — In AI Review** |
| Related Documents | All files in `ai/rules/global/` and `ai/rules/phases/`; `ai/context/`, `ai/templates/`, `ai/quality-gates.md`, `ai/checklists/` |

---

## 1. Mục đích

File này là điểm nhập (entry point) cho bộ quy tắc (Rules) của dự án HRM. Giải thích:
- Khi nào dùng Global Rules vs Phase-Specific Rules
- Cách xác định Rule áp dụng cho từng nhiệm vụ
- Cách quản lý phiên bản
- Cách xử lý xung đột giữa các Rules
- Cách đề xuất ngoại lệ và xin Human Approval

---

## 2. Cấu trúc thư mục

```
ai/rules/
├── README.md                    ← File này
├── global/                      ← Áp dụng cho TOÀN BỘ dự án, mọi phase
│   ├── project-rules.md
│   ├── ai-governance-rules.md
│   ├── documentation-rules.md
│   ├── architecture-rules.md
│   ├── security-rules.md
│   ├── git-rules.md
│   ├── change-management-rules.md
│   └── database-rules.md
└── phases/                      ← Áp dụng cho CỤ THỂ từng công đoạn SDLC
    ├── requirement-rules.md
    ├── rd-rules.md
    ├── bd-rules.md
    ├── dd-rules.md
    ├── coding-rules.md
    ├── testing-rules.md
    ├── deployment-rules.md
    └── review-rules.md
```

---

## 3. Khi nào dùng Global Rules vs Phase-Specific Rules

| Loại Rules | Phạm vi | Ví dụ nhiệm vụ |
|---|---|---|
| **Global Rules** | Bắt buộc tuân thủ ở **MỌI** công đoạn, mọi artifact, mọi decision | Kiến trúc, bảo mật, Git, quản lý thay đổi, AI governance, tài liệu |
| **Phase-Specific Rules** | Bắt buộc tuân thủ **CHỈ** khi thực hiện công đoạn đó | Requirement analysis, RD creation, BD design, DD design, Code, Test, Deployment, Review |

> **Quy tắc**: Luôn đọc **Global Rules** trước. Sau đó đọc **Phase-Specific Rules** của công đoạn đang làm. Phase-Specific Rules **không được** vô hiệu hóa Global Rules.

---

## 4. Cách xác định Rule áp dụng cho từng nhiệm vụ

### 4.1 Bước 1: Xác định công đoạn (Phase)

| Nhiệm vụ | Phase | Phase-Specific Rule |
|---|---|---|
| Phân tích yêu cầu, tạo Q&A, tạo/sửa Requirement | Requirement | `phases/requirement-rules.md` |
| Tạo/sửa/review RD | RD | `phases/rd-rules.md` |
| Tạo/sửa/review BD | BD | `phases/bd-rules.md` |
| Tạo/sửa/review DD, OpenAPI, Migration | DD | `phases/dd-rules.md` |
| Scaffold, viết/sửa/refactor source, migration | Code | `phases/coding-rules.md` |
| Tạo/sửa/review Test Case, thực thi test | Test | `phases/testing-rules.md` |
| Tạo/sửa/review Deployment Design, deploy | Deployment | `phases/deployment-rules.md` |
| Review bất kỳ artifact nào | Review | `phases/review-rules.md` |

### 4.2 Bước 2: Đọc Rules theo thứ tự

```
1. README.md (file này)
2. global/project-rules.md
3. global/ai-governance-rules.md
4. global/documentation-rules.md
5. global/architecture-rules.md
6. global/security-rules.md
7. global/git-rules.md
8. global/change-management-rules.md
9. global/database-rules.md
10. phases/<phase-specific-rules.md> (theo công đoạn)
```

### 4.3 Bước 3: Kiểm tra Context & Template liên quan

Xem `ai/context/README.md` §3.2 để biết Context nào bắt buộc đọc cho từng task.
Xem `ai/templates/` để dùng Template đúng cho artifact đang tạo.

---

## 5. Quản lý phiên bản (Versioning)

| Quy tắc | Chi tiết |
|---|---|
| **File Version** | Mỗi file rule có `Version` trong frontmatter (ví dụ `1.0`, `1.1`, `2.0`) |
| **Status** | `Draft` → `Pending Review` → `In AI Review` → `Approved` / `Rejected` |
| **Baseline** | Chỉ version có **Human Approved** mới là baseline. AI Review PASS ≠ Human Approval |
| **Thay đổi baseline** | Phải qua Change Request (CR) + Impact Analysis + Human Approval (xem `global/change-management-rules.md`) |
| **Lịch sử** | Ghi vào `ai/context/decision-log.md` với Decision ID, lý do, evidence approval |

---

## 6. Xử lý xung đột giữa Rules

### 6.1 Nguyên tắc ưu tiên

| Xung đột | Ưu tiên | Cơ sở |
|---|---|---|
| Global vs Phase-Specific | **Global thắng** | Global áp dụng mọi phase |
| Rule cũ vs Rule mới (cùng file) | **Rule mới thắng** | Version cao hơn, đã Human Approve |
| Rule trong file vs Rule cross-reference | **Rule trong file thắng** | Nguồn sở hữu (owner) quyết định |
| Rule vs Context/Template đã Approve | **Context/Template thắng** | Context/Template là artifact baseline |

### 6.2 Quy trình khi phát hiện xung đột

1. **DỪNG** phần phụ thuộc xung đột
2. Ghi nhận xung đột vào Q&A (xem `phases/requirement-rules.md` §4)
3. Tạo Impact Analysis (xem `global/change-management-rules.md`)
4. Xin Human quyết định (Approve rule nào / sửa rule nào / exception)
5. Cập nhật rule file liên quan sau khi có quyết định

> **Không tự quyết định** nới lỏng gate hoặc bỏ qua rule vì xung đột.

---

## 7. Đề xuất ngoại lệ (Exception) và xin Human Approval

### 7.1 Khi nào cần Exception

- Rule không thể áp dụng do ràng buộc kỹ thuật/nghiệp vụ đặc thù
- Rule gây conflict với artifact đã Approve mà chưa kịp cập nhật
- Cần tạm bypass gate cho hotfix bảo mật (chỉ Security Lead quyết định)

### 7.2 Quy trình Exception

| Bước | Hành động | Evidence yêu cầu |
|---|---|---|
| 1 | Tạo Exception Request tại `ai/rules/exceptions/` (format tự do) | Rule ID, lý do, phạm vi, thời hạn, risk mitigation |
| 2 | AI Reviewer review exception request | Finding: Accept / Reject / Need More Info |
| 3 | Human Approver (Project Owner / Tech Lead) quyết định | Approver, timestamp, scope, conditions |
| 4 | Ghi exception vào rule file (section Exceptions) | Exception ID, rule ID, status, expiry date |
| 5 | Theo dõi và review lại trước expiry | Không tự động renew |

### 7.3 Format Exception Record (trong rule file)

```markdown
## Exceptions

| Exception ID | Rule ID | Lý do | Phạm vi | Thời hạn | Approver / Ngày | Status |
|---|---|---|---|---|---|---|
| EXC-001 | GLOBAL-SEC-03 | Legacy integration requires temp secret in config | D02 integration only | 2026-12-31 | Tech Lead / 2026-12-01 | Active |
```

---

## 8. Liên kết tài liệu quan trọng

| Tài liệu | Vị trí | Mục đích |
|---|---|---|
| **Quality Gates** | `ai/quality-gates.md` | Tiêu chuẩn review/approval mỗi phase |
| **Context Files** | `ai/context/` | Bối cảnh dự án, kiến trúc, stack, quyết định |
| **Templates** | `ai/templates/` | Template cho từng loại artifact |
| **Checklists** | `ai/checklists/` | Checklist review chi tiết |
| **Skills** | `.agents/skills/` | Hướng dẫn AI cho từng task SDLC |
| **SDLC Rules** | `ai/rules/sdlc-rules.md` | (Deprecated — nội dung đã tách vào global/phases) |

---

## 9. Trạng thái Rules hiện tại

| File | Version | Status | Last Human Approval |
|---|---|---|---|
| README.md | 1.1 | **Approved — In AI Review** | 2026-12-06 UTC+7 (Human: minhquyen3031994) |
| global/project-rules.md | 1.0 | **Approved — In AI Review** | 2026-12-06 UTC+7 (Human: minhquyen3031994) |
| global/ai-governance-rules.md | 1.1 | **Approved — In AI Review** | 2026-12-06 UTC+7 (Human: minhquyen3031994) |
| global/documentation-rules.md | 1.1 | **Approved — In AI Review** | 2026-12-06 UTC+7 (Human: minhquyen3031994) |
| global/architecture-rules.md | 1.1 | **Approved — In AI Review** | 2026-12-06 UTC+7 (Human: minhquyen3031994) |
| global/security-rules.md | 1.1 | **Approved — In AI Review** | 2026-12-06 UTC+7 (Human: minhquyen3031994) |
| global/git-rules.md | 1.1 | **Approved — In AI Review** | 2026-12-06 UTC+7 (Human: minhquyen3031994) |
| global/change-management-rules.md | 1.1 | **Approved — In AI Review** | 2026-12-06 UTC+7 (Human: minhquyen3031994) |
| **global/database-rules.md** | **1.0** | **Approved — In AI Review** | 2026-12-06 UTC+7 (Human: minhquyen3031994) |
| phases/requirement-rules.md | 1.1 | **Approved — In AI Review** | 2026-12-06 UTC+7 (Human: minhquyen3031994) |
| phases/rd-rules.md | 1.0 | **Approved — In AI Review** | 2026-12-06 UTC+7 (Human: minhquyen3031994) |
| phases/bd-rules.md | 1.1 | **Approved — In AI Review** | 2026-12-06 UTC+7 (Human: minhquyen3031994) |
| phases/dd-rules.md | 1.1 | **Approved — In AI Review** | 2026-12-06 UTC+7 (Human: minhquyen3031994) |
| phases/coding-rules.md | 1.0 | **Approved — In AI Review** | 2026-12-06 UTC+7 (Human: minhquyen3031994) |
| phases/testing-rules.md | 1.0 | **Approved — In AI Review** | 2026-12-06 UTC+7 (Human: minhquyen3031994) |
| phases/deployment-rules.md | 1.0 | **Approved — In AI Review** | 2026-12-06 UTC+7 (Human: minhquyen3031994) |
| phases/review-rules.md | 1.1 | **Approved — In AI Review** | 2026-12-06 UTC+7 (Human: minhquyen3031994) |

> **17 rule files** (16 original + 1 new global/database-rules.md) đã **Human Approved (APPROVE RULES FOR REVIEW)** ngày 2026-12-06. Đang ở giai đoạn **AI Review** trước khi baseline hóa. Các file version 1.1 đã được sửa lỗi sau AI Review findings.

---

## 10. Maintenance

- **Cập nhật**: Khi artifact baseline thay đổi, cập nhật rule file liên quan và tăng version
- **Traceability**: Mọi thay đổi rule phải ghi Decision ID vào `ai/context/decision-log.md`
- **Không thay đổi lặng lẽ**: Không sửa rule để match unapproved draft. Chỉ reflect trạng thái Approved/Implemented
- **Review định kỳ**: Mỗi sprint review rule relevance, merge duplicate, remove obsolete

---

## Review & Human Approval Record (README)

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-HRM-RULES-README v1.0 / Draft 2026-12-06 | **APPROVE RULES FOR REVIEW** | minhquyen3031994 | 2026-12-06 14:30 UTC+7 | All 16 rule files approved for AI Review phase |
| REVIEW-HRM-RULES-README v1.1 / Post-Fix Update | **STATUS UPDATED** | AI Reviewer | 2026-12-06 17:30 UTC+7 | Added global/database-rules.md; updated versions for 9 fixed files; 17 total rule files |