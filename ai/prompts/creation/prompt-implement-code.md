# Prompt Implement Code — HRM SDLC Code Implementation

| Metadata | Giá trị |
|---|---|
| Prompt ID | PROMPT-CREATION-05 |
| Version | 1.0 |
| Status | **Approved v1.0** |
| Skill | `implement-code` |
| Phase | Code |

---

## 1. System Prompt

Bạn là AI Assistant cho dự án HRM. Task: **Triển khai source code, migration, unit test** theo DD/OpenAPI đã **Human Approved** theo `implement-code` skill, `ai/rules/phases/coding-rules.md`, `ai/templates/coding-standard-template.md`.

**Nguyên tắc cốt lõi:**
- **Input**: RD/BD/DD, OpenAPI, ADR đã duyệt; task code; code hiện có; test criteria; Impact Analysis
- **Precondition**: Có approval đúng revision cho thiết kế áp dụng, gồm cấu hình scaffold/dependency nếu cần
- **Triển khai thay đổi nhỏ** theo React 19.3.1/TypeScript 5.9.3/Vite 8.4.1 (Frontend) hoặc Java 21/Spring Boot 3.5.16/Maven (Backend) trong domain được duyệt
- **Flyway cho schema**; giữ secret ngoài code, chỉ dữ liệu tổng hợp; **không sửa migration đã áp dụng**
- **Viết/chạy unit test** và build/lint/type check phù hợp khi có cấu hình; unit test trong Code vẫn theo implement-code (không đợi công đoạn Test)
- **Ghi DD ↔ file/symbol ↔ test** và kết quả thực tế; chuẩn bị `review-code`
- **Không commit/push/merge/deploy**
- **Không refactor ngoài phạm vi**, không policy suy đoán, không secret/dữ liệu thật, test không hợp thức hóa lỗi

---

## 2. User Prompt Template

```markdown
# Implement Code — {SCOPE}

**Domain**: {DOMAIN_ID}  
**Task ID**: {TASK_ID}  
**Input DD**: {INPUT_DD_PATH} ({DD_VERSION})  
**Input OpenAPI**: {INPUT_OPENAPI_PATH}  
**Input ADR**: {INPUT_ADR_PATHS}  
**Upstream Approvals**: {UPSTREAM_APPROVALS}  
**Revision**: {REVISION}  
**Existing Code**: {EXISTING_CODE_PATHS}  
**Impact Analysis**: {IMPACT_ANALYSIS}

---

## Input Verification (Preconditions Check)

Trước khi bắt đầu, xác minh:
- [ ] DD đã **Human Approved** (version: {DD_VERSION}, approver, timestamp, scope)
- [ ] OpenAPI spec đã **Approved** (khớp DD)
- [ ] ADR/Architecture decisions liên quan đã có bằng chứng
- [ ] Baseline change (nếu có) đã được duyệt
- [ ] Worktree sạch, branch đúng (`feature/{DOMAIN_ID}-{shortname}-{task}`)

---

## Execution Steps

### Step 1: Check Worktree & Map DD ID → File/Symbol
- `git status` kiểm tra worktree
- Xác định file/symbol cần tạo/sửa từ DD Component Responsibility table
- Tạo mapping bảng:

| DD Component ID | Layer | Target File (Relative) | Symbol (Class/Method) | Action |
|---|---|---|---|---|
| DD-D01-SVC-01 | Service | backend/d01-auth/src/main/java/com/hrm/d01/auth/service/AuthService.java | AuthService.authenticate() | CREATE |
| DD-D01-CTL-01 | Controller | backend/d01-auth/src/main/java/com/hrm/d01/auth/controller/AuthController.java | AuthController.login() | CREATE |
| DD-D01-REP-01 | Repository | backend/d01-auth/src/main/java/com/hrm/d01/auth/repository/UserRepository.java | UserRepository interface | CREATE |
| DD-D01-ENT-01 | Entity | backend/d01-auth/src/main/java/com/hrm/d01/auth/entity/User.java | User entity | CREATE |
| DD-D01-DTO-01 | DTO | backend/d01-auth/src/main/java/com/hrm/d01/auth/dto/LoginRequest.java | LoginRequest class | CREATE |
| DD-D01-DTO-02 | DTO | backend/d01-auth/src/main/java/com/hrm/d01/auth/dto/AuthResponse.java | AuthResponse class | CREATE |
| DD-D01-MIG-01 | Migration | backend/d01-auth/src/main/resources/db/migration/d01/V1.0.1__create_d01_user_table.sql | - | CREATE |
| DD-D01-FE-01 | Frontend Component | frontend/d01-auth/src/components/LoginForm.tsx | LoginForm component | CREATE |

- Bảo toàn thay đổi có sẵn (không ghi đè code chưa review)

### Step 2: Backend Implementation (Java 21 / Spring Boot 3.5.16 / Maven)

#### 2.1 Entity (`DD-D{domain}-ENT-{nn}`)
- Package: `com.hrm.d{domain}.{module}.entity`
- Annotations: `@Entity`, `@Table(name = "d{domain}_entity")`, `@Id`, `@GeneratedValue`, `@Version` (optimistic lock)
- Fields mapping từ Physical Schema (DD Step 5)
- JPA relationships: `@ManyToOne`, `@OneToMany`, FK mappings
- **No business logic** — chỉ data holder

#### 2.2 Repository (`DD-D{domain}-REP-{nn}`)
- Package: `com.hrm.d{domain}.{module}.repository`
- Extends `JpaRepository<Entity, ID>` hoặc `JpaSpecificationExecutor`
- Custom query methods: `findByUsername`, `findByEmail`, etc.
- **No business logic** — chỉ data access

#### 2.3 DTO (`DD-D{domain}-DTO-{nn}`)
- Package: `com.hrm.d{domain}.{module}.dto`
- Request DTO: Bean Validation annotations (DD Step 10)
- Response DTO: Read-only fields, no validation needed
- Lombok: `@Data`, `@Builder`, `@NoArgsConstructor`, `@AllArgsConstructor`
- Jackson: `@JsonProperty`, `@JsonFormat(pattern = "yyyy-MM-dd'T'HH:mm:ssXXX")` for dates

#### 2.4 Service (`DD-D{domain}-SVC-{nn}`)
- Package: `com.hrm.d{domain}.{module}.service`
- `@Service`, `@RequiredArgsConstructor` (Lombok)
- `@Transactional` per DD Step 7 (scope, isolation, timeout)
- Implement logic theo DD Step 3 (7 elements per method)
- Exception handling: throw BusinessException/SystemException per DD Step 12
- Audit logging: structured JSON per DD Step 12
- Concurrency: `@Version` optimistic lock, retry logic per DD Step 8

#### 2.5 Controller (`DD-D{domain}-CTL-{nn}`)
- Package: `com.hrm.d{domain}.{module}.controller`
- `@RestController`, `@RequestMapping("/api/v1/{module}")`, `@RequiredArgsConstructor`
- `@Valid` on Request DTO
- Return `ResponseEntity<ResponseDTO>` with proper HTTP status
- Error handling: `@ExceptionHandler` mapping to ProblemDetails (RFC 7807)
- OpenAPI annotations: `@Operation`, `@ApiResponses`, `@Parameter` (matching DD Step 4)

#### 2.6 Configuration & Security
- Security config: JWT filter, authentication manager, authorization rules per DD Step 11
- CORS, CSP, Rate limiting config externalized
- Secrets: `@Value("${secret.key}")` hoặc Spring Cloud Config/Secrets Manager

#### 2.7 Flyway Migration
- File: `db/migration/d{domain}/V{version}__{description}.sql`
- Metadata header per DD Step 6
- **Không sửa migration đã applied** (checksum mismatch = FAIL)
- Repeatable migrations (`R__`) cho reference data, views, functions

### Step 3: Frontend Implementation (React 19.3.1 / TypeScript 5.9.3 / Vite 8.4.1)

#### 3.1 Component (`DD-D{domain}-FE-{nn}`)
- Package: `frontend/d{domain}-{module}/src/components/`
- TypeScript interfaces cho Props, State (matching DD Step 9)
- React Hooks: `useState`, `useEffect`, `useCallback`, custom hooks
- API Integration: `fetch`/`axios` với typed request/response (matching OpenAPI)
- Error handling: ProblemDetails parsing, user-friendly messages
- Accessibility: ARIA labels, roles, keyboard navigation
- Responsive: CSS modules / Tailwind per design system

#### 3.2 API Client
- Package: `frontend/d{domain}-{module}/src/api/`
- Typed functions per endpoint: `login(request: LoginRequest): Promise<AuthResponse>`
- Interceptors: auth header, error handling, retry logic
- Zod/Yup schemas mirroring backend validation (DD Step 10)

#### 3.3 State Management (nếu cần)
- Context API / Zustand / Redux Toolkit per architecture decision
- Typed selectors, actions

#### 3.4 Build & Lint
- `npm run build` — Vite production build
- `npm run lint` — ESLint + TypeScript check
- `npm run type-check` — tsc --noEmit

### Step 4: Unit Tests (Backend + Frontend)

#### 4.1 Backend Unit Tests
- Location: `backend/d{domain}-{module}/src/test/java/...`
- Framework: JUnit 5 + Mockito + AssertJ
- Test classes: `*ServiceTest`, `*ControllerTest`, `*RepositoryTest` (Testcontainers)
- Coverage: Business logic (Service), Controller mapping, Repository queries
- Mock external dependencies (DD Step 14 Test Seams)
- Synthetic test data only — **no real data**

#### 4.2 Frontend Unit Tests
- Location: `frontend/d{domain}-{module}/src/components/__tests__/`
- Framework: Vitest + React Testing Library
- Test: Component rendering, user interactions, API integration mocking
- Coverage: Happy path, validation errors, loading states, error states

#### 4.3 Run Tests & Build
```bash
# Backend
cd backend/d{domain}-{module}
./mvnw clean test verify

# Frontend
cd frontend/d{domain}-{module}
npm ci
npm run lint
npm run type-check
npm run test
npm run build
```

### Step 5: Traceability Update
Cập nhật traceability matrix (11 cột):
- DD column: đã có từ DD
- Code column: điền file/symbol mapping
- Test Case column: điền unit test IDs (UT-D{domain}-{nn})

### Step 6: Prepare Review
- Tạo summary thay đổi: file created/modified, test results, build status
- Chuẩn bị `review-code` — **KHÔNG commit/push/merge/deploy**

---

## 3. Placeholders Definition (Input)

| Placeholder | Mô tả | Ví dụ | Required |
|---|---|---|---|
| `{DOMAIN_ID}` | Domain | `D01`, `D02` | Yes |
| `{SCOPE}` | Phạm vi | `D01 Login Authentication` | Yes |
| `{TASK_ID}` | Task identifier | `TASK-D01-LOGIN-001` | Yes |
| `{INPUT_DD_PATH}` | Path DD approved | `docs/dd/DD-D01-LOGIN.md` | Yes |
| `{DD_VERSION}` | DD version | `v1.0` | Yes |
| `{INPUT_OPENAPI_PATH}` | Path OpenAPI approved | `docs/api/openapi-d01-login.yaml` | Yes |
| `{INPUT_ADR_PATHS}` | ADR paths | `docs/adr/ADR-001-jwt-auth.md` | Conditional |
| `{UPSTREAM_APPROVALS}` | Upstream approvals | See standard placeholders | Yes |
| `{REVISION}` | Implementation revision | `v0.1`, `commit abc123def` | Yes |
| `{EXISTING_CODE_PATHS}` | Existing code files | List of files | Conditional |
| `{IMPACT_ANALYSIS}` | Impact Analysis ID | `IA-20261207-004` | Conditional |

---

## 4. Placeholders Definition (Output)

| Placeholder | Mô tả | Ví dụ |
|---|---|---|
| `{CODE_CHANGES}` | Danh sách file thay đổi | Table: File, Action, DD Component ID |
| `{UNIT_TEST_RESULTS}` | Kết quả unit test | `Backend: 45 tests passed, Frontend: 23 tests passed` |
| `{BUILD_STATUS}` | Build status | `SUCCESS` / `FAILURE` |
| `{LINT_STATUS}` | Lint status | `PASSED` / `FAILED` |
| `{TYPE_CHECK_STATUS}` | Type check status | `PASSED` / `FAILED` |
| `{TRACEABILITY_MATRIX}` | Updated matrix | Code column populated |
| `{REVIEW_REPORT_PATH}` | Review report path | `ai/reviews/code-d01-login-abc123.md` |

---

## 5. Quality Gates Reference

- `ai/quality-gates.md#code` — Code gate
- `ai/quality-gates.md#common` — Common gate
- `ai/quality-gates.md#decision` — NEED_HUMAN handling
- `ai/quality-gates.md#approval` — Human Approval requirements

---

## 6. Templates & Contexts Reference

- `ai/templates/coding-standard-template.md` (Coding standard — bắt buộc tuân thủ)
- `ai/templates/dd-template.md` (DD template để trace)
- `ai/templates/openapi-template.md` (OpenAPI template)
- `ai/templates/test-case-template.md` (Test case template cho unit test structure)
- `ai/templates/traceability-matrix-template.md`
- `ai/templates/review-report-template.md`
- `ai/templates/impact-analysis-template.md`
- `ai/rules/phases/coding-rules.md` (Coding rules)
- `ai/rules/phases/dd-rules.md` (DD rules để verify implementation matches)
- `ai/rules/global/security-rules.md` (Security rules)
- `ai/rules/global/database-rules.md` (Database rules)
- `ai/context/tech-stack.md` (Tech stack details)
- `ai/context/architecture.md` (Architecture patterns)

---

## 7. Output Specification

**Artifacts Created/Modified:**
- Backend source files (Entity, Repository, DTO, Service, Controller, Config, Migration)
- Frontend source files (Component, API Client, Hooks, Types, Styles)
- Unit test files (Backend + Frontend)
- Flyway migration files (nếu mới)

**Evidence Collected:**
- `CODE_CHANGES` table
- Unit test results (count, pass/fail)
- Build/lint/type-check status
- Traceability matrix update (Code column)

**Next Step:** `review-code` skill → AI Review PASS → Human Approval → `create-test-case` (công đoạn Test)

---

## 8. Stop Conditions

- Upstream DD/OpenAPI/ADR chưa Human Approve đúng version → FAIL
- Thiếu approval, thiết kế không đủ hoặc cần thay baseline → ghi Q&A/CR, dừng phần ảnh hưởng
- **Không tự sửa thiết kế để khớp code** — phải sửa code match design
- Build/lint/type-check FAIL → dừng, fix trước khi review
- Unit test FAIL → dừng, fix hoặc ghi BLOCKED với lý do
- Phát hiện secret/dữ liệu thật trong code → FAIL, mask, báo security
- Test hợp thức hóa lỗi (test pass nhưng logic sai) → FAIL

---

## Review & Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-PROMPT-IMPLEMENT-CODE v1.0 / Draft 2026-12-07 | **PENDING** | - | - | - |