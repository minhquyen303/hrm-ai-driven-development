#!/usr/bin/env python3
"""Run DD Phase for D01 Login MVP - Security Config Only."""
import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from core.config import load_config
from core.agent import SDLCBaseAgent


async def run_dd_security():
    config = load_config()
    repo_root = Path(r'c:\Users\minhq\Downloads\HRM-Project\hrm-ai-driven-development')
    agent = SDLCBaseAgent(config=config, use_real_llm=True, repo_root=repo_root)

    task = """Create docs/design/dd-d01-auth-security.md (Security Config) for D01 Login MVP UNBLOCKED SCOPE.

APPROVED SOURCES: BD-D01-AUTH v0.2, RD-D01-AUTH v0.1, OpenAPI spec, Component Table, Sequences, Validation Rules.
NFR-D01-02: JWT HS256, 30min TTL, key >=256-bit env var.
NFR-D01-04: Local HTTP, Production HTTPS via ALB/CloudFront.
NFR-D01-05: Audit log 30d retention, no secrets.
NFR-D01-06: Logout client-side + audit; disable -> token_version++.
QA-D01-23 Option A: unknown email no counter.
Manager scope BLOCKED.

SECURITY CONFIG (per PHASE-DD-11):

1. JWT CONFIGURATION:
   - Algorithm: HS256 (NFR-D01-02)
   - TTL: 30 minutes (1800 seconds) (NFR-D01-02)
   - Signing Key: >=256-bit, loaded from env var JWT_SECRET (NFR-D01-02)
   - Claims: sub (accountId UUID), email, role, token_version, exp, iat
   - Token Version Check: Compare JWT token_version claim with AccountEntity.tokenVersion (NFR-D01-06)

2. SPRING SECURITY CONFIG (SecurityConfig):
   - Permit All: POST /api/auth/login, GET /api/health, GET /api/actuator/health (BD-D01-FN-06)
   - Authenticate All Other: /api/** (authenticated)
   - JWT Filter: JwtAuthenticationFilter (DD-D01-FILTER-01) registered before UsernamePasswordAuthenticationFilter
   - CORS: Allowlist from config (ALLOWED_ORIGINS env var), credentials=true, maxAge=3600
   - CSRF: Disabled (stateless REST)
   - Session Creation: STATELESS
   - Headers: X-Content-Type-Options=nosniff, X-Frame-Options=DENY, Content-Security-Policy=default-src 'self' (NFR-D01-04 prod)
   - Exception Handling: AuthenticationEntryPoint -> 401, AccessDeniedHandler -> 403

3. AUTHENTICATION FILTER (JwtAuthenticationFilter):
   - Extract Bearer token from Authorization header
   - Validate via JwtService (signature, exp, token_version)
   - On valid: set SecurityContext with UsernamePasswordAuthenticationToken (principal=accountId, authorities=role)
   - On invalid: throw AuthenticationException -> 401

4. AUTHORIZATION SERVICE (AuthorizationService - partial):
   - Admin: global access to all resources
   - Employee: self-only access (/api/me, own records)
   - Manager: BLOCKED (QA-D01-21/22 pending)
   - Method: authorize(accountId, resource, action) returns boolean
   - Data Scope Filter: getDataScopeFilter(accountId) returns JPA Specification

5. RATE LIMITING:
   - Endpoint: POST /api/auth/login
   - Limit: 10 requests per minute per IP (configurable)
   - Implementation: Bucket4j or Spring Cloud Gateway (TBD per architecture)
   - Brute-force: 5 failed attempts per email per 15 min -> 15 min lockout (NFR-D01-03, QA-D01-23 Option A)

6. AUDIT LOGGING (AuditService):
   - Events: LOGIN_SUCCESS, LOGIN_FAILED, LOGOUT
   - Structured JSON log: timestamp, level, traceId, spanId, logger, message, context {event, accountId, email, requestId, ip, userAgent}
   - Retention: 30 days application log (NFR-D01-05)
   - No secrets in logs (passwords, tokens redacted)

7. SECRET MANAGEMENT:
   - JWT_SECRET: env var (local), AWS Secrets Manager (prod)
   - DB_PASSWORD: env var (local), AWS Secrets Manager (prod)
   - No secrets in code, config files, or logs

8. CORS / CSP (NFR-D01-04):
   - Local: HTTP allowed, CORS allowlist localhost:5173, localhost:3000
   - Production: HTTPS mandatory via ALB/CloudFront, TLS 1.2+, Secure cookies, HSTS, CSP

MANAGER SCOPE BLOCKED: No Manager-specific authorization logic.

Save to docs/design/dd-d01-auth-security.md via save_document. Source to BD/RD/AC/NFR IDs. Per PHASE-DD-11."""

    result = await agent.run(task)
    print(f"Success: {result.success}")
    print(f"Execution: {result.execution_result.value}")
    print(f"Error: {result.error}")
    if result.usage:
        print(f"Usage: {result.usage.total_tokens} tokens")
    if result.content:
        print(f"Content: {result.content[:2000]}")
    return result.success


if __name__ == "__main__":
    success = asyncio.run(run_dd_security())
    sys.exit(0 if success else 1)