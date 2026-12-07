# Traceability Review Checklist — HRM

| Metadata | Giá trị |
|---|---|
| Document ID | TRACEABILITY-REVIEW-CHECKLIST |
| Version | 1.0 |
| Status | **Approved for AI Review** |
| Related Documents | `ai/rules/phases/review-rules.md`, `ai/quality-gates.md#common`, `ai/templates/traceability-matrix-template.md`, `ai/checklists/common-review-checklist.md` |

---

## Mục đích

Checklist cho **Traceability Review** — kiểm tra tính liên kết hai chiều (bidirectional) và đầy đủ của Traceability Matrix xuyên suốt SDLC. Dùng như một cross-cutting review có thể chạy độc lập hoặc kết hợp với các gate review khác.

Reviewer đánh giá từng item: **PASS / FAIL / NEED_HUMAN / N/A**.

**Phát hiện phải được**:
- Yêu cầu chưa được thiết kế (Requirement → RD gap)
- Thiết kế không có yêu cầu nguồn hoặc quyết định kỹ thuật hợp lệ (Orphan design)
- Code không phù hợp thiết kế (DD → Code gap)
- Yêu cầu chưa được kiểm thử (AC → Test Case gap)
- Test Case chưa có kết quả (TC → Execution Result gap)
- ID sai hoặc tham chiếu đến phiên bản lỗi thời (Stale ID/ref)

---

## 8 Review Criteria

### 1. Customer Requirement → RD (Backward & Forward)
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| TRC-01 | Req→RD | Mọi REQ approved (Confirmed) có mapping đến ít nhất 1 RD UC/AC/NFR/BR | Traceability Matrix | `traceability-matrix-template.md`, `review-rules.md` PHASE-REVIEW-10 | Kiểm tra Matrix col: Requirement → RD/AC | REQ → RD mapping | CRITICAL |
| TRC-02 | Req→RD | Không có REQ approved missing trong RD (Out of Scope có lý do) | Traceability Matrix | `requirement-rules.md` PHASE-REQ-03, `rd-rules.md` | Kiểm tra Requirement column | No orphan REQ | CRITICAL |
| TRC-03 | Req→RD | Mọi RD UC/AC/NFR/BR trace ngược được REQ-ID + Q&A-ID nguồn | Traceability Matrix | `rd-rules.md` PHASE-RD-09, PHASE-RD-05 | Kiểm tra Backward trace | Backward complete | MAJOR |
| TRC-04 | Req→RD | Q&A blocking scope: REQ/UC affected ghi rõ Q&A-ID, Status=Confirmed | Traceability Matrix | `qa-template.md`, `quality-gates.md#qa` | Kiểm tra Q&A column | Q&A traced | MAJOR |

### 2. RD → BD (Backward & Forward)
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| TRC-05 | RD→BD | Mọi RD UC/AC/NFR/BR có mapping đến BD Function/Screen/Flow/Business Rule/Data/API/AuthZ | Traceability Matrix | `bd-rules.md` PHASE-BD-14, `traceability-matrix-template.md` | Kiểm tra Matrix col: RD/AC → BD | RD → BD mapping | CRITICAL |
| TRC-06 | RD→BD | Không có BD Function/Rule/Screen orphan (không trace về RD) | Traceability Matrix | `bd-rules.md` PHASE-BD-14 | Kiểm tra BD column | No orphan BD | CRITICAL |
| TRC-07 | RD→BD | Mọi BD item trace ngược được RD UC/AC/NFR/BR ID | Traceability Matrix | `bd-rules.md` PHASE-BD-14 | Kiểm tra Backward trace | Backward complete | MAJOR |
| TRC-08 | RD→BD | Q&A Confirmed blocking BD scope đã resolved và reflect trong BD | Traceability Matrix | `bd-rules.md` PHASE-BD-17 | Kiểm tra Q&A column | Q&A resolved | MAJOR |

### 3. BD → DD (Backward & Forward)
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| TRC-09 | BD→DD | Mọi BD Function/Screen/Flow/Rule/Data/API/AuthZ có mapping đến DD Component/Method/OpenAPI/Schema/Migration/Validation/AuthZ | Traceability Matrix | `dd-rules.md` PHASE-DD-14, `traceability-matrix-template.md` | Kiểm tra Matrix col: BD → DD/API | BD → DD mapping | CRITICAL |
| TRC-10 | BD→DD | Không có DD Component/Method/OpenAPI/Schema orphan (không trace về BD) | Traceability Matrix | `dd-rules.md` PHASE-DD-14 | Kiểm tra DD column | No orphan DD | CRITICAL |
| TRC-11 | BD→DD | Mọi DD item trace ngược được BD Function/Rule/Screen ID | Traceability Matrix | `dd-rules.md` PHASE-DD-14 | Kiểm tra Backward trace | Backward complete | MAJOR |
| TRC-12 | BD→DD | x-hrm-traceability trong OpenAPI khớp DD Component ID, BD Function ID, AC IDs, NFR IDs | Traceability Matrix | `dd-rules.md` PHASE-DD-04, PHASE-DD-14 | Kiểm tra OpenAPI traceability | OpenAPI trace match | CRITICAL |

### 4. DD → Code / Migration (Backward & Forward)
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| TRC-13 | DD→Code | Mọi DD Component/Method/OpenAPI operation/Schema/Migration có mapping đến Code file/symbol (package, class, method, annotation) | Traceability Matrix | `coding-rules.md`, `traceability-matrix-template.md` | Kiểm tra Matrix col: DD/API → Code/Migration | DD → Code mapping | CRITICAL |
| TRC-14 | DD→Code | Không có Code file/symbol orphan cho business logic (không trace về DD) | Traceability Matrix | `coding-rules.md`, `dd-rules.md` PHASE-DD-14 | Kiểm tra Code column | No orphan Code | MAJOR |
| TRC-15 | DD→Code | Migration files trace về DD Schema/Migration ID | Traceability Matrix | `database-rules.md`, `dd-rules.md` PHASE-DD-06 | Kiểm tra Migration column | Migration traced | MAJOR |
| TRC-16 | DD→Code | Code trace ngược được DD Component/Method/OpenAPI ID | Traceability Matrix | `coding-rules.md`, `dd-rules.md` PHASE-DD-14 | Kiểm tra Backward trace | Backward complete | MAJOR |

### 5. Requirement / Design → Test Case (Backward & Forward)
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| TRC-17 | Design→TC | Mọi AC (Given/When/Then) có ít nhất 1 Test Case mapping | Traceability Matrix | `testing-rules.md`, `traceability-matrix-template.md` | Kiểm tra Matrix col: RD/AC → Test Case | AC → TC mapping | CRITICAL |
| TRC-18 | Design→TC | Mọi BD Business Rule/Validation/Exception có Test Case verify | Traceability Matrix | `bd-rules.md` PHASE-BD-07,08, `testing-rules.md` | Kiểm tra BD → Test Case | BR → TC mapping | MAJOR |
| TRC-19 | Design→TC | Mọi DD Component/Method/AuthZ/Error Handling có Test Case | Traceability Matrix | `dd-rules.md`, `testing-rules.md` | Kiểm tra DD → Test Case | DD → TC mapping | MAJOR |
| TRC-20 | Design→TC | Test Case trace ngược được AC-ID, RD UC, BD FN, DD Component, Code symbols | Traceability Matrix | `test-case-template.md`, `traceability-matrix-template.md` | Kiểm tra TC Traceability section | TC backward complete | MAJOR |
| TRC-21 | Design→TC | Không có Test Case orphan (không trace về AC/Design) | Traceability Matrix | `testing-rules.md` | Kiểm tra Test Case column | No orphan TC | MAJOR |

### 6. Test Case → Test Result (Backward & Forward)
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| TRC-22 | TC→Result | Mọi Test Case (Automated/Manual) có Execution Result: PASS/FAIL/BLOCKED/NOT RUN | Traceability Matrix | `execute-test` skill, `traceability-matrix-template.md` | Kiểm tra Matrix col: Test Case → Execution Result | TC → Result mapping | CRITICAL |
| TRC-23 | TC→Result | Execution Result column populated trong Matrix sau Execute-Test | Traceability Matrix | `execute-test` skill Step 7, `traceability-matrix-template.md` | Kiểm tra Execution Result column | Column populated | MAJOR |
| TRC-24 | TC→Result | Defect ID link từ FAIL Test Case → Defect Record → Affected Code/DD ID | Traceability Matrix | `execute-test` skill Step 4, `traceability-matrix-template.md` | Kiểm tra Defect linkage | Defect traced | MAJOR |
| TRC-25 | TC→Result | NOT RUN Test Case có Reason + Plan, không bị bỏ lặng | Traceability Matrix | `execute-test` skill Step 5 | Kiểm tra NOT RUN entries | Reason + Plan | MAJOR |

### 7. Change Request → Affected Artifacts (Backward & Forward)
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| TRC-26 | CR→Artifacts | CR/IA liệt kê tất cả Affected Artifacts: REQ, RD, BD, DD, API, DB, Code, Test, Deployment, Docs | Traceability Matrix | `change-management-rules.md`, `impact-analysis-template.md` | Kiểm tra IA Affected Artifacts | All affected listed | CRITICAL |
| TRC-27 | CR→Artifacts | Affected Artifacts version bump trong Traceability Matrix | Traceability Matrix | `documentation-rules.md`, `impact-analysis-template.md` | Kiểm tra Version column | Versions incremented | MAJOR |
| TRC-28 | CR→Artifacts | Traceability Matrix cập nhật bidirectional cho affected artifacts (trước và sau change) | Traceability Matrix | `impact-analysis-template.md`, `traceability-matrix-template.md` | Kiểm tra Matrix before/after | Matrix updated | MAJOR |

### 8. Matrix Quality & Stale Reference Detection
| Check ID | Category | Criteria | Applicability | Reference | Verification Method | Expected Evidence | Severity |
|---|---|---|---|---|---|---|---|
| TRC-29 | Quality | Matrix 11 cột đầy đủ: Requirement, Q&A, RD/AC, BD, DD/API, Code/Migration, Test Case, Execution Result, Review/Approval Evidence, Coverage/Gap | Traceability Matrix | `traceability-matrix-template.md`, `review-rules.md` PHASE-REVIEW-10 | Kiểm tra Matrix columns | 11 columns | MAJOR |
| TRC-30 | Quality | ID format validation: REQ-D{nn}, UC-D{nn}, AC-D{nn}, BD-D{nn}, DD-D{nn}, TC-D{nn}, QA-D{nn}, CR-D{nn} | Traceability Matrix | `documentation-rules.md` | Regex check all IDs | Format correct | MAJOR |
| TRC-31 | Stale | Không tham chiếu artifact version cũ (stale version) — version trong Matrix khớp artifact hiện tại | Traceability Matrix | `documentation-rules.md`, `change-management-rules.md` | So khớp Matrix version vs Artifact version | Versions current | CRITICAL |
| TRC-32 | Stale | Không tham chiếu artifact đã Deprecated/Removed | Traceability Matrix | `documentation-rules.md` | Kiểm tra Deprecated refs | No deprecated refs | MAJOR |
| TRC-33 | Stale | Cross-ref ID tồn tại: Q&A-ID → affected RD/BD/DD, CR-ID → affected artifacts | Traceability Matrix | `review-rules.md` PHASE-REVIEW-10 | Kiểm tra Cross-ref validity | Cross-refs valid | MAJOR |
| TRC-34 | Coverage | Coverage/Gap column: "Covered" / "Gap: {missing ID}" / "N/A: {reason}" | Traceability Matrix | `traceability-matrix-template.md` | Kiểm tra Coverage/Gap column | Gap identified | MAJOR |
| TRC-35 | Approval | Review/Approval Evidence column: Review-ID, Gate, Result, Date, Approver | Traceability Matrix | `prompt-approval-record.md`, `traceability-matrix-template.md` | Kiểm tra Approval Evidence column | Evidence recorded | MAJOR |

---

## Scoring & Gate Decision

| Criteria | Result |
|---|---|
| All TRC-01 to TRC-35 PASS | **PASS** → Traceability complete |
| Any FAIL | **FAIL** → Fix traceability → Re-review |
| Any NEED_HUMAN | **NEED_HUMAN** → Block until Human answer |

**Minor remain**: Allowed với impact documented (formatting, minor wording).

---

## Review Record

| Review ID | Gate | Target | Reviewer | Date | Result |
|---|---|---|---|---|---|
| REVIEW-TRC-{SCOPE}-{REV} | Traceability | Traceability-Matrix-{domain}-v{version} | {Name} | {Date} | PASS/FAIL/NEED_HUMAN |

---

## Review & Human Approval Record (Checklist)

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-TRACEABILITY-REVIEW-CHECKLIST v1.0 / Draft 2026-12-07 | **PENDING** | - | - | - |