# Traceability Matrix Template — {{Title}}

| Metadata | Giá trị |
| --- | --- |
| Document ID | {{Document ID}} |
| Version | {{Version}} |
| Status | Draft |
| Related Documents | {{ID, link, version và approval evidence của nguồn}} |
| Domain / Scope | {{Phạm vi}} |
| Owner / Updated | {{Người phụ trách / thời điểm + múi giờ}} |

> Template v2 — Pending Human Approval. Sao chép sang `docs/traceability/`; thay metadata/placeholder; không ghi đè template. ID là placeholder, không áp chuẩn ID toàn dự án. N/A cần lý do; thiếu thông tin ghi Pending/Q&A. Không dữ liệu thật hoặc secret. Template này **không** phê duyệt tài liệu sinh ra.

Áp dụng [Quality Gates](../quality-gates.md), [Project Rules](../rules/global/project-rules.md §GLOBAL-PROJ-06,08,09,10), [Review Rules](../rules/phases/review-rules.md §PHASE-REVIEW-05,07,08,10), [AI Governance Rules](../rules/global/ai-governance-rules.md §GLOBAL-AI-06,07), [Documentation Rules](../rules/global/documentation-rules.md §GLOBAL-DOC-06) và [Traceability Matrix](traceability-matrix-template.md) (self-reference cho nested matrix).

## 1. Phạm vi & Baseline

{{Domain/phạm vi, bộ revision đối chiếu và người duy trì. Dùng ID hiện có; không áp chuẩn ID toàn dự án khi chưa chốt.}}

| Baseline Artifact | Version | Approval Date | Approver |
| --- | --- | --- | --- |
| {{Requirement}} | {{v.x.x}} | {{YYYY-MM-DD}} | {{Name}} |
| {{Q&A}} | {{v.x.x}} | {{YYYY-MM-DD}} | {{Name}} |
| {{RD}} | {{v.x.x}} | {{YYYY-MM-DD}} | {{Name}} |
| {{BD}} | {{v.x.x}} | {{YYYY-MM-DD}} | {{Name}} |
| {{DD}} | {{v.x.x}} | {{YYYY-MM-DD}} | {{Name}} |
| {{OpenAPI}} | {{v.x.x}} | {{YYYY-MM-DD}} | {{Name}} |
| {{Code}} | {{Commit/Tag}} | {{YYYY-MM-DD}} | {{Name}} |
| {{Test Case}} | {{v.x.x}} | {{YYYY-MM-DD}} | {{Name}} |
| {{Test Execution}} | {{Run ID}} | {{YYYY-MM-DD}} | {{Name}} |
| {{Review/Approval}} | {{Record ID}} | {{YYYY-MM-DD}} | {{Name}} |

## 2. Matrix

Mỗi ô artifact có ID, link/section và version/hash; nhiều-nhiều có thể dùng nhiều dòng. Bước sau chưa tạo ghi Pending/Not created; N/A có lý do. Không tạo liên kết giả hoặc commit chỉ để điền bảng.

| Requirement | Q&A | RD / AC | BD | DD / API | Code File/Symbol / Migration | Test Case | Execution Result | Review / Approval Evidence | Coverage / Gap |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| {{ID/link/version}} | {{Reference}} | {{Reference}} | {{Reference}} | {{Reference}} | {{Reference hoặc Pending}} | {{Reference hoặc Pending}} | {{Run/build hoặc Pending}} | {{Reference hoặc Pending}} | {{Covered / Gap / Pending + lý do}} |

### 2.1 Example Row (for reference)
| REQ-D01-01 | QA-D01-01 | RD-D01-AC-01 | BD-D01-FN-01 | DD-D01-01 | `AuthController.login()` | TC-D01-01 | RUN-2025-001 PASS | REVIEW-D01-CODE-v1 | Covered |
| REQ-D01-02 | QA-D01-02 | RD-D01-AC-02 | BD-D01-FN-01 | DD-D01-01 | `JwtService.generate()` | TC-D01-02 | RUN-2025-001 PASS | REVIEW-D01-CODE-v1 | Covered |

## 3. Traceability Flow

```mermaid
flowchart LR
  REQ[Requirement] <--> RD[RD / AC]
  RD <--> BD[BD]
  BD <--> DD[DD / API]
  DD <--> CODE[Code / Migration]
  CODE <--> TC[Test Case]
  RD -. Expected Result .-> TC
  TC --> RUN[Execution Result]
  REQ -.-> QA[Q&A]
  QA -.-> RD
  BD -.-> CR[Change Request]
  CR -.-> IA[Impact Analysis]
  IA -.-> ALL[All Artifacts]
```

## 4. Coverage Gaps & Change Impact

| Affected ID | Missing / Orphan Link | Gate Ảnh hưởng | Q&A / CR / Impact Analysis | Xử lý |
| --- | --- | --- | --- | --- |
| {{ID}} | {{Khoảng trống: Missing test case, Missing DD, Orphan code...}} | {{Gate: Test / Code Review / Deployment}} | {{Link}} | {{Hành động: Create test / Update DD / Delete code...}} |

> Không yêu cầu Code/Test tồn tại khi review RD/BD; đánh giá đến công đoạn hiện tại. Mỗi Test Case phải truy về Acceptance Criteria và thiết kế liên quan khi chúng là input của Test.

## 5. Bidirectional Traceability Check

| Check | Result | Evidence |
| --- | --- | --- |
| Mọi Requirement có ít nhất 1 AC | {{Pass/Fail}} | {{Link}} |
| Mọi AC có ít nhất 1 Test Case | {{Pass/Fail}} | {{Link}} |
| Mọi Test Case trace về AC + RD/BD/DD | {{Pass/Fail}} | {{Link}} |
| Mọi Code symbol trace về DD/BD | {{Pass/Fail}} | {{Link}} |
| Mọi Migration trace về DD | {{Pass/Fail}} | {{Link}} |
| Mọi Open Q&A có Affected IDs | {{Pass/Fail}} | {{Link}} |
| Không có Orphan Artifact (không trace upstream) | {{Pass/Fail}} | {{Link}} |

## 6. Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
| --- | --- | --- | --- | --- |
| {{Link hoặc Pending}} | Pending | {{Cần chỉ định}} | {{Pending}} | {{Pending}} |

> Chỉ ghi Approve / Request changes / Reject khi có quyết định thực tế đúng phiên bản. Template hoặc AI Review PASS **không** phê duyệt tài liệu sinh ra.