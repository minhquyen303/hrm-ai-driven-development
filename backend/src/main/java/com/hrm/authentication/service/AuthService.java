package com.hrm.authentication.service;

import com.hrm.authentication.dto.AccountInfo;
import com.hrm.authentication.dto.AccountResponse;
import com.hrm.authentication.dto.LoginRequest;
import com.hrm.authentication.dto.LoginResponse;
import com.hrm.authentication.entity.AccountEntity;
import com.hrm.authentication.exception.AccessDeniedException;
import com.hrm.authentication.exception.BadCredentialsException;
import com.hrm.authentication.exception.LockedException;
import com.hrm.authentication.repository.AccountRepository;
import jakarta.servlet.http.HttpServletRequest;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.nio.charset.StandardCharsets;
import java.time.Instant;
import java.util.Optional;
import java.util.UUID;

@Service
@RequiredArgsConstructor
@Slf4j
public class AuthService {

    private static final int MAX_PASSWORD_BYTES = 72;

    private final AccountRepository accountRepository;
    private final PasswordEncoder passwordEncoder;
    private final JwtService jwtService;
    private final BruteForceService bruteForceService;
    private final AuditService auditService;
    private final AuthorizationService authorizationService;

    /**
     * Authenticates user credentials and returns JWT token on success.
     * Implements QA-D01-23 Option A: unknown email logs failure only, no counter increment.
     * Transaction boundary: failed_count/lockout/audit MUST commit even on failure (noRollbackFor).
     */
    @Transactional(noRollbackFor = {BadCredentialsException.class, LockedException.class})
    public LoginResponse login(LoginRequest request, HttpServletRequest httpRequest) {
        String email = request.getEmail().toLowerCase().trim();
        String password = request.getPassword();

        // UTF-8 byte length validation (REQ-D01-15, QA-D01-07) - inline check
        if (password.getBytes(StandardCharsets.UTF_8).length > MAX_PASSWORD_BYTES) {
            throw new BadCredentialsException("Password exceeds 72 bytes");
        }

        String ip = getClientIp(httpRequest);
        String userAgent = httpRequest.getHeader("User-Agent");
        UUID requestId = UUID.randomUUID();

        Optional<AccountEntity> accountOpt = accountRepository.findByEmail(email);

        if (accountOpt.isEmpty()) {
            // QA-D01-23 Option A: Unknown email - log audit, generic 401, NO counter increment
            auditService.log(AuditService.Event.LOGIN_FAILED, null, email, requestId, ip, userAgent);
            log.warn("Login failed: unknown email {}", email);
            throw new BadCredentialsException();
        }

        AccountEntity account = accountOpt.get();

        // Check account status
        if (!"ACTIVE".equals(account.getStatus())) {
            auditService.log(AuditService.Event.LOGIN_FAILED, account.getId(), email, requestId, ip, userAgent);
            throw new AccessDeniedException("Account is inactive");
        }

        // Check lockout
        if (account.getLockedUntil() != null && account.getLockedUntil().isAfter(Instant.now())) {
            auditService.log(AuditService.Event.LOGIN_FAILED, account.getId(), email, requestId, ip, userAgent);
            throw new LockedException("Account is locked due to multiple failed login attempts. Try again later.");
        }

        // Verify password
        if (!passwordEncoder.matches(password, account.getPasswordHash())) {
            // Increment failed counter (known account)
            bruteForceService.recordFailure(email, true);
            auditService.log(AuditService.Event.LOGIN_FAILED, account.getId(), email, requestId, ip, userAgent);
            throw new BadCredentialsException();
        }

        // Success - reset counter
        bruteForceService.resetCounter(email);

        // Generate JWT token
        String accessToken = jwtService.createToken(account);

        // Audit success
        auditService.log(AuditService.Event.LOGIN_SUCCESS, account.getId(), email, requestId, ip, userAgent);

        log.info("Login successful for {}", email);

        return LoginResponse.builder()
                .accessToken(accessToken)
                .tokenType("Bearer")
                .expiresIn(1800) // 30 minutes in seconds
                .account(toAccountInfo(account))
                .build();
    }

    /**
     * Gets current user info from account ID (validated by JWT filter).
     */
    @Transactional(readOnly = true)
    public AccountResponse getCurrentUser(UUID accountId) {
        AccountEntity account = accountRepository.findById(accountId)
                .orElseThrow(() -> new BadCredentialsException("Account not found"));

        if (!"ACTIVE".equals(account.getStatus())) {
            throw new AccessDeniedException("Account is inactive");
        }

        return toAccountResponse(account);
    }

    /**
     * Logs out user - audit logging and token version increment for immediate invalidation (NFR-D01-06).
     */
    @Transactional
    public void logout(UUID accountId, HttpServletRequest httpRequest) {
        AccountEntity account = accountRepository.findById(accountId)
                .orElseThrow(() -> new BadCredentialsException("Account not found"));

        String ip = getClientIp(httpRequest);
        String userAgent = httpRequest.getHeader("User-Agent");
        UUID requestId = UUID.randomUUID();

        // Increment token_version to invalidate all existing tokens immediately (NFR-D01-06)
        account.setTokenVersion(account.getTokenVersion() + 1);
        accountRepository.save(account);

        // Audit logout
        auditService.log(AuditService.Event.LOGOUT, accountId, account.getEmail(), requestId, ip, userAgent);

        log.info("Logout successful for {}", account.getEmail());
    }

    private AccountInfo toAccountInfo(AccountEntity account) {
        return AccountInfo.builder()
                .id(account.getId())
                .email(account.getEmail())
                .role(account.getRole())
                .status(account.getStatus())
                .employeeId(null) // D02 integration pending
                .build();
    }

    private AccountResponse toAccountResponse(AccountEntity account) {
        return AccountResponse.builder()
                .accountId(account.getId())
                .email(account.getEmail())
                .role(account.getRole())
                .status(account.getStatus())
                .employeeId(null) // D02 integration pending
                .build();
    }

    private String getClientIp(HttpServletRequest request) {
        String xForwardedFor = request.getHeader("X-Forwarded-For");
        if (xForwardedFor != null && !xForwardedFor.isEmpty()) {
            return xForwardedFor.split(",")[0].trim();
        }
        String xRealIp = request.getHeader("X-Real-IP");
        if (xRealIp != null && !xRealIp.isEmpty()) {
            return xRealIp;
        }
        return request.getRemoteAddr();
    }
}