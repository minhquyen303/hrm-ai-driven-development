# Security Rules — HRM

| Metadata | Giá trị |
|---|---|
| Document ID | GLOBAL-SEC |
| Version | 1.1 |
| Status | **Approved — In AI Review** |
| Related Documents | `ai/rules/README.md`, `ai/rules/global/project-rules.md`, `ai/rules/global/architecture-rules.md`, `ai/context/architecture.md §9`, `ai/context/decision-log.md (DEC-101–125)`, `ai/context/tech-stack.md`, `ai/rules/phases/coding-rules.md`, `ai/rules/phases/deployment-rules.md` |

---

## Mục đích

Định nghĩa quy tắc bảo mật bắt buộc: secrets management, data protection, authentication, authorization, validation, audit, CI/CD security.

---

## Rules

| Rule ID | Rule | Level | Reason | Verification Method |
|---|---|---|---|---|
| GLOBAL-SEC-01 | **Không hardcode secret**: Không chứa password, token, API key, khóa ký (JWT signing key), DB password trong source code, config file commit, migration, test, documentation, Dockerfile. Inject qua environment variable / secret provider (`.env` local, AWS Secrets Manager prod). File mẫu (`.env.example`) chỉ ghi tên biến + placeholder. | MUST | Secret leakage prevention; decision-log DEC-104, DEC-112 | Grep scan: no real secret pattern in git history; `.env` gitignored; Secrets Manager used in prod |
| GLOBAL-SEC-02 | **Không log/in secret ra output**: Không ghi JWT, password hash, token, PII nhạy cảm vào log (stdout, file, CloudWatch, audit log). Error message không leak stack trace/internal detail ra client. | MUST | Information leakage; architecture.md §9 | Log audit: no JWT/password in log; error response RFC 7807 no stack trace |
| GLOBAL-SEC-03 | **Không dùng dữ liệu thật**: Mọi fixture, seed, test data, demo data, documentation example phải là **synthetic data** (tổng hợp, không copy bản ghi thật rồi đổi tên). Không dùng real employee data, real password, real credential. | MUST | Privacy compliance; project-rules.md GLOBAL-PROJ-04; decision-log DEC-010 | Data scan: no real PII pattern; seed script generates synthetic only |
| GLOBAL-SEC-04 | **Authentication**: Spring Security + JWT (HS256, 30min TTL, no refresh token). Signing key ≥256-bit từ env/Secrets Manager. Login: POST `/api/auth/login` email/password. Public endpoints: chỉ `/api/auth/login`, `/api/health`. | MUST | Approved decisions DEC-101–104, DEC-107, DEC-121 | Security config matches; health/login only public endpoints |
| GLOBAL-SEC-05 | **Authorization**: Backend enforce **RBAC + Data Scope** (Default Deny). Permission Matrix (PERM-D01-AUTH) định nghĩa Resource×Action×Role (ALLOW/DENY/SCOPED). Data Scope: Admin=All, Manager=Managed, Employee=Self. KHÔNG chỉ dựa UI/role name. | MUST | Business-context.md BR-CTX-02, BR-CTX-03; DEC-114, DEC-115 | Code: authZ at service layer; integration test 403/200 per matrix |
| GLOBAL-SEC-06 | **Validation tại Backend**: Input validation (Bean Validation JSR-380) trên DTO tại Controller/Service. Business rule validation tại Service. Frontend validation chỉ UX, không thay thế backend. SQL injection prevention: JPA/hibernate parameter binding only, no raw SQL concatenation. | MUST | Defense in depth; coding-rules.md | Code: @Valid on DTO; service validation; no string-concat SQL |
| GLOBAL-SEC-07 | **Password Policy**: BCrypt cost=12 (DEC-102). Min 12 chars, max 72 bytes UTF-8 (BCrypt limit). Không complexity requirement, không expiry, không history (DEC-113). | MUST | Approved policy; decision-log DEC-102, DEC-113 | BCrypt cost=12 in code; validation min 12/max 72 bytes |
| GLOBAL-SEC-08 | **Token Revocation**: Logout = client clear token + audit log. Disable account = `token_version++` → old JWT rejected. Không blacklist, không server-side session (stateless). | MUST | Approved design DEC-112; stateless scaling | Code: token_version check in JWT filter; no blacklist table |
| GLOBAL-SEC-09 | **Brute-force Protection**: 5 failed attempts / 15 min per email → lockout 15 min. Success resets counter. Unknown email handling per QA-D01-23 (Pending). **Rule này sẽ update khi QA-D01-23 Confirmed.** | MUST | Approved DEC-106; QA-D01-23 open | Code: failed_login_count, locked_until logic; integration test; update when QA-D01-23 Confirmed |
| GLOBAL-SEC-10 | **Audit Log**: Events LOGIN_SUCCESS, LOGIN_FAILED, LOGOUT. App log (structured JSON), retention 30 days. Không ghi password, JWT, PII nhạy cảm. Business audit (DD define) riêng. | MUST | Approved DEC-111; architecture.md §9 | Log format JSON; 30d retention config; no secret in log |
| GLOBAL-SEC-11 | **Transport Security**: Production HTTPS mandatory (ALB/CloudFront TLS termination). Local HTTP allowed. CORS: configured allowlist only, no wildcard. CSP: restrictive policy. Security headers: HSTS, X-Frame-Options, X-Content-Type-Options, Referrer-Policy. | MUST | Approved DEC-107, DEC-108, DEC-109; architecture.md §9 | Nginx/Spring Security config: headers present; TLS in prod |
| GLOBAL-SEC-12 | **Least Privilege (CI/CD/Infra)**: GitHub Actions: minimal permissions (contents: read, id-token: write for OIDC). AWS: IAM role per service, no admin. Secrets: Secrets Manager, rotation policy. No hardcoded credential in pipeline. | MUST | Supply chain security; deployment-rules.md | IAM policy review; Secrets Manager used; no secret in workflow YAML |
| GLOBAL-SEC-13 | **Dependency Scanning**: `mvnw dependency-check:check` / `npm audit` trong CI. Block Critical/High vulnerability. License check: Apache-2.0/MIT/BSD preferred, GPL avoided. | MUST | Supply chain; tech-stack.md §5 | CI pipeline: dependency check runs; fail on Critical/High |
| GLOBAL-SEC-14 | **Không tự ý gửi code/data ra ngoài**: Không gọi API bên ngoài (AI service, logging SaaS, monitoring) trừ khi Human Approve integration đó. Telemetry/analytics mặc định tắt. | MUST | Data sovereignty; ai-governance-rules.md GLOBAL-AI-11 | Network egress audit; no unexpected outbound connection |

---

## Exceptions

| Exception ID | Rule ID | Lý do | Phạm vi | Thời hạn | Approver / Ngày | Status |
|---|---|---|---|---|---|---|
| (none) | — | — | — | — | — | — |

---

## Review & Human Approval Record

| AI Review / Target Version | Human Decision | Approver | Thời điểm + Múi giờ | Evidence / Phạm vi |
|---|---|---|---|---|
| REVIEW-GLOBAL-SEC v1.0 / Draft 2026-12-06 | **APPROVE RULES FOR REVIEW** | minhquyen3031994 | 2026-12-06 14:30 UTC+7 | Approved for AI Review with 15 other rule files |
| REVIEW-GLOBAL-SEC v1.1 / Fix FIND-RULES-010 | **FIX APPLIED** | AI Reviewer | 2026-12-06 16:20 UTC+7 | GLOBAL-SEC-09: added note "Rule này sẽ update khi QA-D01-23 Confirmed" |

> **Versioning per** `change-management-rules.md` GLOBAL-CM-10: Version chỉ tăng khi có Human Approve. AI Review PASS ≠ version bump.