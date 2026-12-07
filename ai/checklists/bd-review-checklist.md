# BD Review Checklist — HRM

| Metadata | Giá trị |
|---|---|
| Document ID | BD-REVIEW-CHECKLIST |
| Version | 1.0 |
| Status | **Approved — In AI Review** |
| Related Documents | `ai/rules/phases/bd-rules.md` (PHASE-BD-15), `ai/rules/phases/review-rules.md`, `ai/quality-gates.md#bd`, `ai/templates/bd-template.md`, `ai/context/design-principles.md` |

---

## Mục đích

Checklist 17 categories cho **BD Review Gate**. Reviewer đánh giá từng category: PASS / FAIL / NEED_HUMAN.

BD chỉ PASS khi **TẤT CẢ 17 categories PASS** (hoặc NEED_HUMAN resolved). Minor có thể remain với impact documented.

---

## 17 Review Categories

### 1. Requirement Coverage (Phủ thích yêu cầu)
- [ ] Mọi REQ approved trong scope có mapping tới BD Function
- [ ] Không có REQ approved missing trong BD
- [ ] Out of Scope REQ không xuất hiện trong BD
- [ ] Q&A Confirmed blocking BD scope đã resolved và reflect trong BD

### 2. Business Accuracy (Độ chính xác nghiệp vụ)
- [ ] Business Rule logic đúng theo Q&A Confirmed + RD approved
- [ ] Calculation formula đúng (leave balance, escalation timeout, etc.)
- [ ] State transition đúng (LeaveRequest, WorkflowInstance, Employee status)
- [ ] Exception outcome đúng (HTTP status, error code, user message)

### 3. Business Completeness (Độ đầy đủ nghiệp vụ)
- [ ] Mọi Function có đủ 11 fields (PHASE-BD-03)
- [ ] Mọi Use Case từ RD có ít nhất 1 Function cover
- [ ] Alternative/Exception flow cover tất cả error scenario từ RD
- [ ] Data Processing cover CRUD cho mọi logical entity

### 4. Human Readability (Khả năng đọc hiểu)
- [ ] Viết business-first: vấn đề nghiệp vụ → yêu cầu → rule → AC
- [ ] Ngôn ngữ tự nhiên + thuật ngữ từ glossary.md
- [ ] Có bảng, ví dụ synthetic data, wireframe text, Mermaid diagram
- [ ] Status label rõ ràng: Confirmed/Proposal/Pending/Q&A/N/A

### 5. Screen Design (Thiết kế màn hình)
- [ ] Wireframe text/layout cho mọi screen có UI
- [ ] Screen Item table: item ID, label, type, validation, required, event
- [ ] Screen Event table: event ID, trigger, action, next screen/state
- [ ] Screen Transition diagram (Mermaid) cho flow phức tạp
- [ ] Phân biệt Confirmed vs Proposed

### 6. Processing Flow (Luồng xử lý)
- [ ] Main flow: numbered steps, description, BR ref, data access, authZ check, error handling
- [ ] Alternative flow: A1, A2... format
- [ ] Exception flow: E1, E2... format
- [ ] Mermaid diagram cho flow phức tạp
- [ ] Mỗi step trace được BR-ID, AC-ID

### 7. Business Rules & Validation (Quy tắc & Validation nghiệp vụ)
- [ ] BR table: BR-ID (từ RD + mới tại BD), validation rule, permission check, exception outcome
- [ ] Validation rule: field, condition, error message, error code
- [ ] Permission check: resource, action, role, data scope condition
- [ ] Exception outcome: condition, HTTP status, error code, user message, system behavior
- [ ] Không duplicate FR — BR là logic/ràng buộc

### 8. Exception Handling (Xử lý ngoại lệ)
- [ ] Mọi Function liệt kê exception scenario: condition, HTTP status, error code, user message, system behavior
- [ ] Align với RD error scenario
- [ ] Error code tuân thủ RFC 7807 type convention
- [ ] Retry/rollback/audit behavior specified

### 9. Data Design (Thiết kế dữ liệu)
- [ ] ER Diagram (Mermaid) cho domain
- [ ] Logical Entity table: entity, attribute, type, PK/FK/UK, ownership (Owned/Cross-ref Read-only)
- [ ] Cross-domain reference: read-only, interface needed
- [ ] **Không** physical schema (column length, index, partition) — việc DD

### 10. API Design (Thiết kế API)
- [ ] Endpoint list: method, path, summary, function ID ref
- [ ] Request/Response structure: logical fields (không full JSON)
- [ ] AuthZ intent per endpoint: role, scope
- [ ] Error responses: HTTP status, error code
- [ ] **Đây là design-time interface contract** — DD refine, không đổi business meaning

### 11. Authorization Design (Thiết kế phân quyền)
- [ ] Permission Matrix mapping: resource×action×role per function
- [ ] Data Scope rules per function: Admin/Manager/Employee
- [ ] Enforcement point: backend service
- [ ] Default Deny
- [ ] Cross-domain scope interface: định nghĩa interface contract (D01 gọi D02)

### 12. NFR Mapping (Ánh xạ phi chức năng)
- [ ] Mỗi NFR từ RD map đến design decision: caching, indexing, async, pagination, rate limiting, encryption, retention, availability
- [ ] Design decision trace về NFR-ID
- [ ] NFR measurable target achievable từ design

### 13. Cross-Section Consistency (Nhất quán cross-section)
- [ ] Function ↔ Screen ↔ Flow ↔ Data ↔ API ↔ AuthZ ↔ NFR nhất quán
- [ ] Screen item ↔ API field ↔ data attribute aligned
- [ ] Business rule ↔ validation ↔ exception outcome aligned
- [ ] Cross-reference table all aligned

### 14. Traceability (Trải nghiệm)
- [ ] Mọi function, rule, screen item, logical entity, API endpoint, authZ rule trace về RD/AC/NFR ID
- [ ] Downstream (DD/Code/Test) = Pending/Not created
- [ ] Không tạo liên kết giả
- [ ] Traceability matrix 11 columns updated

### 15. Design Boundary (Ranh giới thiết kế)
- [ ] **Không** class/method design, annotation
- [ ] **Không** full physical schema
- [ ] **Không** API contract hoàn chỉnh (request/response JSON schema)
- [ ] **Không** algorithm implement
- [ ] **Không** validation logic chi tiết (regex, custom validator)
- [ ] **Không** error code mapping đầy đủ
- [ ] **Không** transaction boundary, isolation level, concurrency control
- [ ] **Không** sequence diagram chi tiết (object lifecycle)
- [ ] **Không** security config chi tiết (CORS origins, CSP directives)

### 16. MVP Scope (Phạm vi MVP)
- [ ] **PASS Criteria**: Không feature ngoài approved MVP scope (GLOBAL-PROJ-01, GLOBAL-PROJ-02)
- [ ] Không implement Out of Scope: Attendance, Payroll, Recruitment, Performance, AI Agent, Advanced Auth, Complex Workflow, Real Data
- [ ] Domain chỉ D01–D05

### 17. Open Q&A (Câu hỏi còn mở)
- [ ] **PASS Criteria**: Tất cả Q&A blocking BD scope đều Confirmed
- [ ] Không có Open/Answered Q&A trong blocked scope
- [ ] Q&A không blocking BD scope có thể remain Open (documented)

---

## Scoring & Gate Decision

| Category Result | Gate Impact |
|---|---|
| **PASS** | Category satisfied |
| **FAIL** | **Gate FAIL** — Fix required, re-review |
| **NEED_HUMAN** | **Gate FAIL** — Block cho đến khi Human answer |
| **Minor remain** | Category PASS với impact documented |

**Overall Gate PASS**: All 17 categories PASS (Minor remain allowed with documentation).

---

## Review Record

| Review ID | Gate | Target | Reviewer | Date | Result |
|---|---|---|---|---|---|
| REVIEW-BD-{SCOPE}-{REV} | BD | BD-{domain}-v{version} | {Name} | {Date} | PASS/FAIL/NEED_HUMAN |

---

## Review & Human Approval Record (Checklist)

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-BD-REVIEW-CHECKLIST v1.0 / Draft 2026-12-06 | **APPROVE FOR AI REVIEW** | minhquyen3031994 | 2026-12-06 17:15 UTC+7 | Created per fix plan; approved for AI Review |