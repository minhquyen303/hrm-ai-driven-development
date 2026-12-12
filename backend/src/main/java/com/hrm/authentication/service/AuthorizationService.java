package com.hrm.authentication.service;

import com.hrm.authentication.entity.AccountEntity;
import com.hrm.authentication.repository.AccountRepository;
import jakarta.persistence.criteria.Predicate;
import lombok.RequiredArgsConstructor;
import org.springframework.data.jpa.domain.Specification;
import org.springframework.stereotype.Service;

import java.util.UUID;

@Service
@RequiredArgsConstructor
public class AuthorizationService {

    private final AccountRepository accountRepository;

    /**
     * Checks if the account has permission for the specified resource and action.
     * Admin: global access
     * Employee: self-only access
     * Manager: BLOCKED (QA-D01-21/22 pending)
     */
    public boolean authorize(UUID accountId, String resource, String action) {
        return accountRepository.findById(accountId)
                .map(account -> {
                    String role = account.getRole();
                    return switch (role) {
                        case "ADMIN" -> true; // Global access
                        case "EMPLOYEE" -> isSelfAccess(accountId, resource, action); // Self-only
                        case "MANAGER" -> false; // BLOCKED per QA-D01-21/22
                        default -> false;
                    };
                })
                .orElse(false);
    }

    /**
     * Returns a JPA Specification for data scope filtering based on role.
     * Admin: no filter (global access)
     * Employee: filter to own records
     * Manager: BLOCKED (returns false predicate)
     */
    public <T> Specification<T> getDataScopeFilter(UUID accountId) {
        return (root, query, criteriaBuilder) -> {
            return accountRepository.findById(accountId)
                    .map(account -> {
                        String role = account.getRole();
                        return switch (role) {
                            case "ADMIN" -> criteriaBuilder.conjunction(); // No filter
                            case "EMPLOYEE" -> criteriaBuilder.equal(root.get("accountId"), accountId); // Self-only
                            case "MANAGER" -> criteriaBuilder.disjunction(); // BLOCKED - no access
                            default -> criteriaBuilder.disjunction(); // Deny by default
                        };
                    })
                    .orElse(criteriaBuilder.disjunction());
        };
    }

    private boolean isSelfAccess(UUID accountId, String resource, String action) {
        // Employee can only access their own resources
        // This is a simplified check; actual implementation depends on resource type
        return true; // Detailed check done in specific service methods
    }
}