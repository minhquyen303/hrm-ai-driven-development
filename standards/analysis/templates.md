# HRM — Analysis Templates

| Metadata | Giá trị |
| --- | --- |
| Document ID | HRM-ANALYSIS-TEMPLATES |
| Version | 1.0 |
| Status | **Approved — Baseline** |
| Source | Phase S3.2 — Analysis Templates Build; references S1 (`CLAUDE.md`), S2 (`shared/*`), S3.1 (`analysis-standard.md`), Phase 0 (`ai/templates/requirement-template.md`, `ai/templates/qa-template.md`, `ai/templates/rd-template.md`, `shared/document-standard.md`) |
| Related Documents | [Global Rules](../shared/global-rules.md), [Project Context](../shared/project-context.md), [Technical Standard](../shared/technical-standard.md), [Document Standard](../shared/document-standard.md), [Review Standard](../shared/review-standard.md), [Phase Standard Structure](../shared/phase-standard-structure.md), [Analysis Standard](analysis-standard.md) |
| Domain / Owner | Governance HRM / Project Owner |
| Handoff | S3.3 — Generation Prompt |

---

## 1. Mục đích

File này định nghĩa **3 Template CORE** phục vụ Analysis Agent:

1. **Input Template** — Tiếp nhận yêu cầu khách hàng (raw input)
2. **Q&A Template** — Quản lý câu hỏi làm rõ yêu cầu
3. **Confirmed Requirements Template** — Tổng hợp yêu cầu đã xác nhận để chuyển sang RD Agent

Các template tuân thủ:
- `shared/document-standard.md` — Document ID, Version, Status, Traceability 10 cột, Metadata, Naming
- `analysis-standard.md` — AN-02 (Requirement Integrity), AN-03 (Clarification), AN-04 (Business Decision), AN-05 (Confirmation & Handoff)
- Phase 0 templates — Chỉ tham chiếu, không duplicate toàn bộ nội dung

---

## 2. Input Template — Customer Requirement Intake

### 2.1 Metadata

| Field | Giá trị |
| --- | --- |
| Document ID | `REQ-INPUT-D{domain}-{shortname}` |
| Version | `0.1` (draft) |
| Status | `Draft` |
| Related Documents | Project Context, Domain Context, Analysis Standard |
| Domain / Scope | D01–D05 hoặc Cross-domain |
| Owner / Updated | Analyst / {{YYYY-MM-DD Asia/Tokyo}} |

### 2.2 Template Structure

```markdown
# Customer Requirement Input — {{Title}}

| Metadata | Giá trị |
| --- | --- |
| Document ID | {{REQ-INPUT-D{domain}-{shortname}}} |
| Version | 0.1 |
| Status | Draft |
| Domain / Scope | {{D01–D05 or Cross-domain}} |
| Requester | {{Tên/Vai trò người yêu cầu}} |
| Date Received | {{YYYY-MM-DD}} |
| Source Reference | {{Meeting ID / Email / Document link}} |

---

## 1. Business Objective

{{Mô tả mục tiêu nghiệp vụ, pain point hiện tại, kết quả mong đợi. Trích dẫn charter/approved source nếu có.}}

---

## 2. Customer Requirements (Raw)

{{Nội dung yêu cầu ban đầu từ khách hàng: hội thoại, email, document, pasted content. Ghi nguyên văn hoặc tóm tắt chính xác, không tự bổ sung.}}

---

## 3. Known Constraints

| Constraint ID | Mô tả ràng buộc | Nguồn | Trạng thái |
| --- | --- | --- | --- |
| {{CON-xx}} | {{Mô tả}} | {{Source}} | {{Confirmed / Pending}} |

---

## 4. Domain & Scope

| Domain | Phân tích yêu cầu | Ghi chú |
| --- | --- | --- |
| {{D01–D05}} | {{Yes/No}} | {{Note}} |

---

## 5. Source References

| Ref ID | Loại nguồn | Link / Mô tả | Ngày |
| --- | --- | --- | --- |
| {{SRC-xx}} | Meeting / Email / Doc / Chat | {{Link}} | {{YYYY-MM-DD}} |

---

## 6. Initial Q&A (Nếu đã có câu hỏi ban đầu)

| Q&A ID | Câu hỏi | Affected Area | Trạng thái |
| --- | --- | --- | --- |
| {{QA-xx}} | {{Câu hỏi}} | {{Requirement/Feature}} | {{Open}} |

---

> **Lưu ý**: Template này cho phép thông tin chưa đầy đủ. Không yêu cầu người dùng cung cấp đầy đủ mọi field trước khi bắt đầu phân tích. Không tự điền thông tin chưa được khách hàng xác nhận.
```

### 2.3 Usage Notes

- Dùng khi tiếp nhận yêu cầu mới từ khách hàng
- Lưu tại `docs/requirements/input/` (folder tự tạo khi cần)
- Phân tích Agent sẽ chuyển đổi sang Normalized Requirements + Q&A
- ID format: `REQ-INPUT-D{domain}-{shortname}` (ví dụ: `REQ-INPUT-D01-AUTH`)

---

## 3. Q&A Template — Question Management

### 3.1 Metadata

| Field | Giá trị |
| --- | --- |
| Document ID | `QA-D{domain}-{shortname}` |
| Version | `0.1` (draft) |
| Status | `Draft` |
| Related Documents | Input Requirement, Analysis Standard, Requirement Rules |
| Domain / Scope | D01–D05 hoặc Cross-domain |
| Owner / Updated | Analyst / {{YYYY-MM-DD Asia/Tokyo}} |

### 3.2 Template Structure

```markdown
# Q&A Log — {{Title}}

| Metadata | Giá trị |
| --- | --- |
| Document ID | {{QA-D{domain}-{shortname}}} |
| Version | 0.1 |
| Status | Draft |
| Related Requirement | {{REQ-INPUT-D{domain}-{shortname}} / REQ-D{domain}-{nn}} |
| Domain / Scope | {{D01–D05 or Cross-domain}} |
| Owner / Updated | {{Analyst}} / {{YYYY-MM-DD Asia/Tokyo}} |

---

## 1. Context & Source

| Trường | Giá trị |
| --- | --- |
| Requirement Document | {{ID, link, version, approval evidence}} |
| Trigger | {{New Q&A / Re-review after change / Clarification for RD/BD}} |
| Scope | {{Requirement IDs / Feature areas covered}} |

---

## 2. Q&A Log

Lặp cho mỗi câu hỏi. Giữ ID ổn định: `QA-D{domain}-{nn}`.

| Q&A ID | Question | Context / Background | Affected Req/AC IDs | Answerer Role | Status | Answer / Decision | Evidence / Link | Decision Date |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| {{QA-xx}} | {{Câu hỏi rõ ràng, không giả định câu trả lời}} | {{Tại sao cần hỏi, constraint gì}} | {{REQ/AC IDs}} | {{BA/PO/Architect/Security/DBA}} | {{Open / Answered / Confirmed / Deferred}} | {{Trả lời có bằng chứng hoặc "Deferred to {phase}"}} | {{Link doc/comment}} | {{YYYY-MM-DD}} |

### 2.1 Resolved Questions (Confirmed)

| Q&A ID | Question | Decision | Affected IDs | Evidence |
| --- | --- | --- | --- | --- |
| {{QA-xx}} | {{...}} | {{Confirmed value}} | {{IDs}} | {{Link}} |

### 2.2 Open / Blocking Questions

| Q&A ID | Question | Affected IDs | Blocker For | Owner / Due Date |
| --- | --- | --- | --- | --- |
| {{QA-xx}} | {{...}} | {{IDs}} | {{RD/BD/DD/Code}} | {{Assigned / YYYY-MM-DD}} |

### 2.3 Deferred Questions

| Q&A ID | Question | Defer Reason | Target Phase | Owner |
| --- | --- | --- | --- | --- |
| {{QA-xx}} | {{...}} | {{Không ảnh hưởng MVP / cần research}} | {{Phase 2 / RD / BD}} | {{Assigned}} |

---

## 3. Impact on Downstream Artifacts

| Q&A ID | Requirement Change | RD Impact | BD Impact | DD Impact | Test Impact | Deployment Impact |
| --- | --- | --- | --- | --- | --- | --- |
| {{QA-xx}} | {{Yes/No + detail}} | {{Yes/No + detail}} | {{Yes/No + detail}} | {{Yes/No + detail}} | {{Yes/No + detail}} | {{Yes/No + detail}} |

---

## 4. Traceability Summary

| Q&A ID | Requirement ID | RD / AC ID | BD ID | DD / API ID | Decision Status |
| --- | --- | --- | --- | --- | --- |
| {{IDs}} | {{Reference}} | Pending / Not created | Pending / Not created | Pending / Not created | {{Open / Answered / Confirmed / Deferred}} |

---

## 5. Review & Human Approval Record

### 5.1 AI Review

| Review ID / Version | Result | Findings | Independent Reviewer / Date |
| --- | --- | --- | --- |
| {{Link / Pending}} | Pending | {{Link}} | {{Reviewer}} |

### 5.2 Human Approval

| Decision | Approver | Timestamp + Timezone | Exact Version/Scope | Evidence |
| --- | --- | --- | --- | --- |
| Pending | {{Unassigned until confirmed}} | Pending | {{Version/hash and scope}} | Pending |

---

> **Lưu ý quan trọng**:
> - Mỗi câu hỏi có ID và nguồn tham chiếu tương ứng
> - Câu hỏi rõ ràng, tập trung vào một vấn đề nghiệp vụ
> - Answer do khách hàng hoặc người có thẩm quyền cung cấp/xác nhận
> - Phân biệt rõ: **Open** (chưa trả lời), **Answered** (có trả lời, chưa Human Confirm), **Confirmed** (có bằng chứng Human Confirm), **Deferred** (hoãn)
> - **Không tự tạo câu trả lời thay khách hàng** (AN-04.1)
> - **Không đánh dấu Confirmed khi câu trả lời vẫn chưa đầy đủ** (AN-05.1)
> - Q&A **chặn** RD/BD khi còn Open (AN-05.2)
> - Tận dụng quy định ID (`QA-D{domain}-{nn}`) và Status hiện có (`requirement-rules.md` PHASE-REQ-07)
```

### 3.3 Status Definitions (per `requirement-rules.md` PHASE-REQ-07)

| Status | Ý nghĩa | Có thể dùng làm Business Rule? |
| --- | --- | --- |
| **Open** | Chưa có câu trả lời | ❌ Không |
| **Answered** | Có câu trả lời nhưng **chưa Human Confirm** | ❌ Không |
| **Confirmed** | Có câu trả lời + **bằng chứng Human Confirm** (approver, timestamp, evidence link) | ✅ Có |
| **Deferred** | Hoãn sang phase sau, không chặn MVP | ❌ Không |

> **AI Recommendation ≠ Human Answer ≠ Confirmed Requirement** (AN-04.2)

### 3.4 Usage Notes

- Dùng cho mọi Q&A trong Analysis Phase
- Lưu tại `docs/qa/`
- Một file Q&A có thể cover nhiều requirement cùng domain
- Cập nhật liên tục khi có câu trả lời mới

---

## 4. Confirmed Requirements Template — Handoff to RD Agent

### 4.1 Metadata

| Field | Giá trị |
| --- | --- |
| Document ID | `REQ-CONFIRMED-D{domain}-{shortname}` |
| Version | `0.1` (draft) → `1.0` (baseline sau Human Approval) |
| Status | `Draft` → `Approved — Baseline` |
| Related Documents | Input Requirement, Q&A Log, Analysis Standard, RD Rules |
| Domain / Scope | D01–D05 hoặc Cross-domain |
| Owner / Updated | Analyst / {{YYYY-MM-DD Asia/Tokyo}} |

### 4.2 Template Structure

```markdown
# Confirmed Requirements — {{Title}}

| Metadata | Giá trị |
| --- | --- |
| Document ID | {{REQ-CONFIRMED-D{domain}-{shortname}}} |
| Version | 0.1 |
| Status | Draft |
| Related Documents | Input: {{REQ-INPUT-ID}}, Q&A: {{QA-ID}}, Analysis Standard |
| Domain / Scope | {{D01–D05 or Cross-domain}} |
| Owner / Updated | {{Analyst}} / {{YYYY-MM-DD Asia/Tokyo}} |

---

## 1. Domain / Scope

| Domain | In Scope (MVP) | Out of Scope (MVP) | Reason |
| --- | --- | --- | --- |
| {{D01–D05}} | {{Feature areas}} | {{Feature}} | {{Deferred to phase 2 / Not needed / Explicit decision}} |

> Out of Scope **phải có lý do cụ thể**, không để "Pending" hoặc "TBD" (AN-02.5)

---

## 2. Confirmed Requirements

Chỉ đưa yêu cầu có căn cứ xác nhận hợp lệ (Confirmed status + Human Approval evidence).

| Requirement ID | Requirement | Type | Source / Q&A Ref | Status |
| --- | --- | --- | --- | --- |
| {{REQ-D{domain}-{nn}}} | {{Mô tả yêu cầu nghiệp vụ}} | {{FR/NFR/BR/CON/DR}} | {{REQ-INPUT-ID / QA-D{domain}-{nn}}} | {{Confirmed}} |

### 2.1 Functional Requirements (FR)

| Req ID | Name | Description | Actor | Priority | AC IDs | Source / Q&A Ref |
| --- | --- | --- | --- | --- | --- | --- |
| {{REQ-xx}} | {{Tên}} | {{Mô tả nghiệp vụ}} | {{Actor}} | {{High/Med/Low}} | {{AC IDs}} | {{Confirmed / QA-ID}} |

### 2.2 Non-Functional Requirements (NFR)

| NFR ID | Category | Requirement | Threshold / Metric | Source / Q&A Ref |
| --- | --- | --- | --- | --- |
| {{NFR-xx}} | {{Performance/Security/Usability...}} | {{Yêu cầu}} | {{Ngưỡng đo lường}} | {{Confirmed / QA-ID}} |

> NFR **phải có tiêu chí đo lường** (AN-02.4, PHASE-REQ-12)

### 2.3 Business Rules (BR)

| Rule ID | Condition | Required Outcome | Source / Q&A Ref |
| --- | --- | --- | --- |
| {{BR-D{domain}-{nn}}} | {{Điều kiện approved}} | {{Kết quả approved}} | {{Confirmed / QA-ID}} |

> BR tách biệt FR — BR là logic/ràng buộc nghiệp vụ (AN-02.4, PHASE-REQ-10)

### 2.4 Data Requirements (Logical)

| Data Concept | Owner | Attributes (Logical) | Relationships | Lifecycle Rules | Source / Q&A Ref |
| --- | --- | --- | --- | --- | --- |
| {{Logical entity}} | {{Domain}} | {{Thuộc tính nghiệp vụ}} | {{Mối quan hệ approved}} | {{Quy tắc vòng đời}} | {{Confirmed / QA-ID}} |

> Chỉ mức logical; Physical schema là việc DD (AN-01.3, PHASE-REQ-13)

### 2.5 Acceptance Criteria (AC)

| AC ID | Requirement ID | Scenario | Given / When / Then | Priority | Source / Q&A Ref |
| --- | --- | --- | --- | --- | --- |
| {{AC-D{domain}-{nn}}} | {{REQ-xx}} | {{Tên kịch bản}} | {{Gherkin hoặc mô tả rõ ràng}} | {{High/Med/Low}} | {{Confirmed / QA-ID}} |

> Format **Given/When/Then** (ưu tiên) hoặc Measurable Criteria (AN-02.4, PHASE-REQ-11)

### 2.6 Authorization Requirements

| Req ID | Permission Matrix Ref | Data Scope Rule | Enforcement Point |
| --- | --- | --- | --- |
| {{REQ-xx}} | {{PERM-D{domain}-{id}}} | {{Admin=All / Manager=Managed / Employee=Self}} | {{Backend Service Layer}} |

> Tham chiếu Permission Matrix; Default deny (AN-01.3, PHASE-REQ-14)

---

## 3. Outstanding Issues (Nếu còn)

| Issue ID | Mô tả vấn đề | Affected Req IDs | Blocker For | Resolution Plan | Target Date |
| --- | --- | --- | --- | --- | --- |
| {{ISS-xx}} | {{Vấn đề CORE chưa giải quyết}} | {{IDs}} | {{RD/BD/DD}} | {{Q&A pending / CR needed}} | {{YYYY-MM-DD}} |

> **Nếu có Outstanding Issues CORE → KHÔNG chuyển sang RD** (AN-05.2, AN-05.3)

---

## 4. Source References

| Ref ID | Source Type | Document ID | Version | Approval Evidence | Link |
| --- | --- | --- | --- | --- | --- |
| {{SRC-xx}} | Input Requirement | {{REQ-INPUT-ID}} | {{ver}} | {{Approval record}} | {{Link}} |
| {{SRC-xx}} | Q&A Log | {{QA-ID}} | {{ver}} | {{Approval record}} | {{Link}} |

---

## 5. Traceability Matrix (10 cột per `shared/document-standard.md` §7)

| Requirement | Q&A | RD / AC | BD | DD / API | Code / Migration | Test Case | Execution Result | Review / Approval Evidence | Coverage / Gap |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| {{REQ-ID}} | {{QA-ID}} | Pending | Pending | Pending | Pending | Pending | Pending | {{AI Review ID / Approval Record}} | {{% / Missing IDs}} |

> Bidirectional: Backward (→ Source) + Forward (→ Downstream, Pending nếu chưa tạo)

---

## 6. Review & Human Approval Record

### 6.1 AI Review

| Review ID / Version | Result | Findings | Independent Reviewer / Date |
| --- | --- | --- | --- |
| {{REVIEW-REQ-{domain}-{rev}}} | {{PASS/FAIL/NEED_HUMAN}} | {{Link}} | {{Reviewer}} |

### 6.2 Human Approval

| Decision | Approver | Timestamp + Timezone | Exact Version/Scope | Evidence |
| --- | --- | --- | --- | --- |
| {{Approve / Request Changes / Reject}} | {{Project Owner / PO / Business Lead}} | {{YYYY-MM-DD HH:MM Asia/Tokyo}} | {{Version/hash and scope}} | {{Review link, evidence}} |

---

> **Yêu cầu bắt buộc (AN-05)**:
> - Chỉ đưa yêu cầu có căn cứ xác nhận hợp lệ vào Confirmed Requirements
> - Có khả năng truy xuất về yêu cầu ban đầu hoặc Q&A tương ứng (Traceability Matrix)
> - **Không chuyển giả định hoặc đề xuất chưa xác nhận thành Requirement** (AN-04.3)
> - **Không bỏ qua các vấn đề CORE chưa được giải quyết** (AN-05.2)
> - Phân biệt việc xác nhận từng yêu cầu với Human Approval của toàn bộ tài liệu
> - **Không cho phép chuyển sang RD khi chưa đáp ứng Quality Gate** (AN-05.3):
>   - Requirement Gate: PASS + Human Approval
>   - Q&A Gate: PASS + Human Approval
> - Đây là tài liệu đầu vào của RD Agent, **không phải** tài liệu RD hoàn chỉnh
```

### 4.3 Usage Notes

- Dùng khi đã hoàn tất Q&A cycle và có đủ Confirmed Requirements
- Lưu tại `docs/requirements/confirmed/`
- Input chính cho RD Agent (`create-rd` skill)
- Phải pass **Requirement Gate** VÀ **Q&A Gate** (cả AI Review + Human Approval) trước khi handoff
- Version bump lên `1.0` chỉ sau Human Approval baseline

---

## 5. Template Cross-Reference Summary

| Template | Document ID Format | Primary Use | Stored In |
| --- | --- | --- | --- |
| **Input Template** | `REQ-INPUT-D{domain}-{shortname}` | Intake raw customer requirements | `docs/requirements/input/` |
| **Normalized Requirement** | `REQ-D{domain}-{nn}` | Normalized, classified requirements for Requirement Gate | `docs/requirements/` |
| **Q&A Template** | `QA-D{domain}-{shortname}` | Manage clarification questions | `docs/qa/` |
| **Confirmed Requirements** | `REQ-CONFIRMED-D{domain}-{shortname}` | Handoff to RD Agent | `docs/requirements/confirmed/` |

### 5.1 Traceability Flow

```
Input Template (REQ-INPUT-*)
      ↓ Normalize & Classify
Normalized Requirement (REQ-D{domain}-{nn})
      ↓ Requirement Gate PASS + Human Approval
Gap Detection → Q&A Template (QA-D{domain}-*)
      ↓ Human Answers + Confirmation
      ↓ Q&A Gate PASS + Human Approval
Confirmed Requirements (REQ-CONFIRMED-*)
      ↓ Independent Review + Human Approval
RD Agent (create-rd) → RD Document (RD-D{domain}-*)
```

### 5.2 ID Format Compliance (per `shared/document-standard.md` §2)

| Artifact | Format | Example |
| --- | --- | --- |
| Requirement | `REQ-D{domain}-{nn}` | `REQ-D01-01` |
| Q&A | `QA-D{domain}-{nn}` | `QA-D01-03` |
| RD | `RD-D{domain}-{nn}` | `RD-D01-04` |
| Confirmed Requirements | `REQ-CONFIRMED-D{domain}-{shortname}` | `REQ-CONFIRMED-D01-AUTH` |
| Input Requirement | `REQ-INPUT-D{domain}-{shortname}` | `REQ-INPUT-D01-AUTH` |

---

## 6. Shared Standard Compliance

| Requirement | Compliance |
| --- | --- |
| **Document ID Format** (§2) | All templates use approved formats |
| **Versioning** (§3) | Semantic versioning (0.x draft → 1.0 baseline) |
| **Status Labels** (§4) | Draft / Pending Review / Approved — In AI Review / Approved — Baseline |
| **Frontmatter Metadata** (§5) | Document ID, Version, Status, Source, Related Documents, Domain, Owner |
| **Naming Convention** (§6) | kebab-case files, domain-prefixed artifact IDs |
| **Traceability Matrix** (§7) | 10 columns aligned with template v2 |
| **Template Compliance** (§8) | Required sections present; N/A with reason |
| **Glossary Governance** (§9) | Terminology references `ai/context/glossary.md` |
| **Decision Log** (§10) | Changes tracked via Decision ID |

---

## 7. Trạng thái nguồn tham chiếu (tại 2026-12-10)

| Template nguồn Phase 0 | Version | Status | Tái sử dụng trong S3.2 |
|---|---|---|---|
| `ai/templates/requirement-template.md` | v2 | Pending Human Approval | Sections 1, 2, 3, 4, 5, 6, 7, 9 → Confirmed Requirements Template; full template → Normalized Requirement artifact |
| `ai/templates/qa-template.md` | v2 | Pending Human Approval | Sections 1, 2, 3, 4 → Q&A Template |
| `ai/templates/rd-template.md` | v2 | Pending Human Approval | Structure reference for Confirmed Requirements output |
| `shared/document-standard.md` | 1.0 | **Approved — Baseline** | All formatting, ID, traceability, metadata rules |

---

## 8. Versioning & Maintenance

- **Version**: Semantic versioning (0.1 draft → 1.0 approved baseline)
- **Cập nhật**: Khi baseline thay đổi (Human Approved), cập nhật file này và tăng version
- **Traceability**: Ghi thay đổi vào `../ai/context/decision-log.md` kèm Decision ID
- **Không thay đổi lặng lẽ**: Không sửa để match unapproved draft. Chỉ reflect trạng thái **Approved** hoặc **Implemented**

---

## 9. Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| Independent Review PASS / 0.1 | **APPROVE S3.2** | Project Owner | 2026-12-10 Asia/Tokyo | 16/16 PASS, 0 MUST FIX; Targeted ID Format Verification PASS; S3.2 Analysis Templates — Input, Q&A, Confirmed Requirements |
| Targeted Independent Re-review / 0.1 | **RE-APPROVE AFFECTED SECTIONS** | Project Owner | 2026-12-10 Asia/Tokyo | RV-01 to RV-13 PASS; Normalized Requirement artifact, §5 Cross-Reference & Traceability Flow, §7 Reference Status, §10 Appendix Mapping re-verified; MF-01, MF-02 impact resolved |
| Final Independent Review (S3.5) / 1.0 | **APPROVE ANALYSIS STANDARD V1.0** | Project Owner | 2026-12-10 Asia/Tokyo | S3.1–S3.4 PASS; S3.5 Demo Test PASS (Requirement Gate APPROVED, Q&A Gate APPROVED, Consolidation complete); 0 remaining MUST FIX; Deferred Minor accepted; Demo Evidence exported SHA-256 4f02614d0fad4fa28ffd3b59bcfc74a80b4fbac5103d0e3c85f36b298026900a |

---

## 10. Phụ lục: Mapping tới Phase 0 Templates

| S3.2 Template Section | Phase 0 Source | Phase 0 Section | Status |
|---|---|---|---|
| Input Template (Section 2) | (New — simplified intake) | — | New |
| Normalized Requirement | `requirement-template.md` | Full template (adopted) | Pending Human Approval |
| Q&A Template (Section 3) | `qa-template.md` | All sections | Pending Human Approval |
| Confirmed Requirements (Section 4) | `requirement-template.md` | Sections 1, 2, 3, 4, 5, 6, 7, 9 | Pending Human Approval |
| Traceability Matrix | `traceability-matrix-template.md` | 10 columns | Pending Human Approval |
| Metadata Frontmatter | `document-standard.md` §5 | Frontmatter fields | **Approved — Baseline** |

> **Lưu ý**: S3.2 templates **tham chiếu và điều chỉnh** Phase 0 templates cho Analysis Agent workflow. Phase 0 templates vẫn dùng cho manual process. S3.2 không thay thế Phase 0 templates.