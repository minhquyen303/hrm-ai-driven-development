package com.hrm.authentication.service;

import com.hrm.authentication.entity.AccountEntity;
import com.hrm.authentication.repository.AccountRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.CommandLineRunner;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.Optional;

@Service
@RequiredArgsConstructor
@Slf4j
public class DemoSeedService implements CommandLineRunner {

    // Exact synthetic V3 hash; only canonical demo accounts may be initialized once.
    private static final String V3_PLACEHOLDER_HASH =
            "$2a$12$R.9u4qKx2g1y3z5w6v7u8u9u9u9u9u9u9u9u9u9u9u9u9u9u9u9u9";

    private final AccountRepository accountRepository;
    private final PasswordEncoder passwordEncoder;

    @Value("${demo.accounts.enabled:false}")
    private boolean enabled;

    @Value("${demo.accounts.admin.email:admin@demo}")
    private String adminEmail;

    @Value("${demo.accounts.admin.password:}")
    private String adminPassword;

    @Value("${demo.accounts.manager.email:manager@demo}")
    private String managerEmail;

    @Value("${demo.accounts.manager.password:}")
    private String managerPassword;

    @Value("${demo.accounts.employee.email:employee@demo}")
    private String employeeEmail;

    @Value("${demo.accounts.employee.password:}")
    private String employeePassword;

    @Override
    @Transactional
    public void run(String... args) {
        if (!enabled) {
            log.info("Demo account seeding disabled");
            return;
        }

        seedDemoAccount(adminEmail, adminPassword, "ADMIN");
        seedDemoAccount(managerEmail, managerPassword, "MANAGER");
        seedDemoAccount(employeeEmail, employeePassword, "EMPLOYEE");

        log.info("Demo account seeding completed");
    }

    private void seedDemoAccount(String email, String password, String role) {
        Optional<AccountEntity> existing = accountRepository.findByEmail(email);
        if (existing.isPresent()) {
            AccountEntity account = existing.get();
            if (("admin@demo".equals(email) || "manager@demo".equals(email)
                    || "employee@demo".equals(email))
                    && V3_PLACEHOLDER_HASH.equals(account.getPasswordHash())) {
                requirePassword(password, role);
                account.setPasswordHash(passwordEncoder.encode(password));
                accountRepository.save(account);
            }
            // DD: BD-D01-FN-07. Preserve real credentials and all other state.
            return;
        } else {
            requirePassword(password, role);
            AccountEntity account = AccountEntity.builder()
                    .email(email)
                    .passwordHash(passwordEncoder.encode(password))
                    .role(role)
                    .status("ACTIVE")
                    .tokenVersion(0)
                    .failedLoginCount(0)
                    .build();
            accountRepository.save(account);
            log.debug("Created new demo account: {}", email);
        }
    }
    private void requirePassword(String password, String role) {
        if (password == null || password.isBlank()) {
            throw new IllegalStateException("Demo password must be supplied via environment for " + role + " account");
        }
    }

}