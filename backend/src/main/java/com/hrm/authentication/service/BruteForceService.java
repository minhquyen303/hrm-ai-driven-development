package com.hrm.authentication.service;

import com.hrm.authentication.entity.AccountEntity;
import com.hrm.authentication.repository.AccountRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.time.Instant;
import java.util.Optional;

@Service
@RequiredArgsConstructor
@Slf4j
public class BruteForceService {

    private static final int MAX_FAILED_ATTEMPTS = 5;
    private static final long LOCKOUT_WINDOW_MINUTES = 15;
    private static final long LOCKOUT_DURATION_MINUTES = 15;

    private final AccountRepository accountRepository;

    /**
     * Records a failed login attempt.
     * For unknown emails (QA-D01-23 Option A): logs audit only, NO counter increment.
     * For known emails: increments counter, checks lockout threshold.
     */
    @Transactional
    public void recordFailure(String email, boolean knownAccount) {
        if (!knownAccount) {
            // QA-D01-23 Option A: unknown email - no counter increment, no lockout
            log.debug("Failed login for unknown email: {}", email);
            return;
        }

        Optional<AccountEntity> accountOpt = accountRepository.findByEmail(email);
        if (accountOpt.isEmpty()) {
            return;
        }

        AccountEntity account = accountOpt.get();
        Instant now = Instant.now();

        // Reset window if expired
        if (account.getFailedLoginWindowStart() != null &&
                account.getFailedLoginWindowStart().plusSeconds(LOCKOUT_WINDOW_MINUTES * 60).isBefore(now)) {
            account.setFailedLoginCount(0);
            account.setFailedLoginWindowStart(null);
        }

        // Increment counter
        int newCount = account.getFailedLoginCount() + 1;
        account.setFailedLoginCount(newCount);

        if (account.getFailedLoginWindowStart() == null) {
            account.setFailedLoginWindowStart(now);
        }

        // Check lockout threshold
        if (newCount >= MAX_FAILED_ATTEMPTS) {
            account.setLockedUntil(now.plusSeconds(LOCKOUT_DURATION_MINUTES * 60));
            log.warn("Account locked due to {} failed attempts: {}", MAX_FAILED_ATTEMPTS, email);
        }

        accountRepository.save(account);
    }

    /**
     * Resets failed login counter on successful authentication.
     */
    @Transactional
    public void resetCounter(String email) {
        Optional<AccountEntity> accountOpt = accountRepository.findByEmail(email);
        if (accountOpt.isPresent()) {
            AccountEntity account = accountOpt.get();
            account.setFailedLoginCount(0);
            account.setFailedLoginWindowStart(null);
            account.setLockedUntil(null);
            account.setLastLoginAt(Instant.now());
            accountRepository.save(account);
        }
    }

    /**
     * Checks if account is currently locked.
     */
    public boolean isLocked(String email) {
        return accountRepository.findByEmail(email)
                .map(account -> account.getLockedUntil() != null && account.getLockedUntil().isAfter(Instant.now()))
                .orElse(false);
    }
}