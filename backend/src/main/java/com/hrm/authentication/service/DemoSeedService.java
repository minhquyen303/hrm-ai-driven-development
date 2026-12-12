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

import java.util.List;
import java.util.Optional;

@Service
@RequiredArgsConstructor
@Slf4j
public class DemoSeedService implements CommandLineRunner {

    private final AccountRepository accountRepository;
    private final PasswordEncoder passwordEncoder;

    @Value("${demo.accounts.enabled:true}")
    private boolean enabled;

    @Value("${demo.accounts.admin.email:admin@demo}")
    private String adminEmail;

    @Value("${demo.accounts.admin.password:AdminPass123!}")
    private String adminPassword;

    @Value("${demo.accounts.manager.email:manager@demo}")
    private String managerEmail;

    @Value("${demo.accounts.manager.password:ManagerPass123!}")
    private String managerPassword;

    @Value("${demo.accounts.employee.email:employee@demo}")
    private String employeeEmail;

    @Value("${demo.accounts.employee.password:EmployeePass123!}")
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

        log.info("Demo accounts seeded/updated successfully");
    }

    private void seedDemoAccount(String email, String password, String role) {
        Optional<AccountEntity> existing = accountRepository.findByEmail(email);
        if (existing.isPresent()) {
            AccountEntity account = existing.get();
            account.setRole(role);
            account.setPasswordHash(passwordEncoder.encode(password));
            account.setStatus("ACTIVE");
            accountRepository.save(account);
            log.debug("Updated existing demo account: {}", email);
        } else {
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
}