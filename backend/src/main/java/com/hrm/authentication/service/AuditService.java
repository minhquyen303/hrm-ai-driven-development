package com.hrm.authentication.service;

import com.hrm.authentication.entity.AccountEntity;
import com.hrm.authentication.repository.AuditLogRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.time.Instant;
import java.util.UUID;

@Service
@RequiredArgsConstructor
@Slf4j
public class AuditService {

    private final AuditLogRepository auditLogRepository;

    public enum Event {
        LOGIN_SUCCESS,
        LOGIN_FAILED,
        LOGOUT
    }

    @Transactional
    public void log(Event event, UUID accountId, String email, UUID requestId, String ipAddress, String userAgent) {
        com.hrm.authentication.entity.AuditLogEntity auditLog = com.hrm.authentication.entity.AuditLogEntity.builder()
                .event(event.name())
                .accountId(accountId)
                .email(email)
                .timestamp(Instant.now())
                .requestId(requestId)
                .ipAddress(ipAddress)
                .userAgent(userAgent)
                .build();

        auditLogRepository.save(auditLog);

        // Structured JSON log for observability
        log.info("Authentication event: {}", event.name(),
                "accountId", accountId,
                "email", email,
                "requestId", requestId,
                "ip", ipAddress,
                "userAgent", userAgent);
    }
}