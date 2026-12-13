package com.hrm.authentication.filter;

import com.hrm.authentication.entity.AccountEntity;
import com.hrm.authentication.repository.AccountRepository;
import com.hrm.authentication.service.JwtService;
import jakarta.servlet.FilterChain;
import jakarta.servlet.ServletException;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.lang.NonNull;
import org.springframework.security.authentication.UsernamePasswordAuthenticationToken;
import org.springframework.security.core.authority.SimpleGrantedAuthority;
import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.web.filter.OncePerRequestFilter;

import java.io.IOException;
import java.util.List;
import java.util.UUID;

@RequiredArgsConstructor
@Slf4j
public class JwtAuthenticationFilter extends OncePerRequestFilter {

    private static final String AUTHORIZATION_HEADER = "Authorization";
    private static final String BEARER_PREFIX = "Bearer ";

    private final JwtService jwtService;
    private final AccountRepository accountRepository;

    @Override
    protected void doFilterInternal(@NonNull HttpServletRequest request,
                                    @NonNull HttpServletResponse response,
                                    @NonNull FilterChain filterChain) throws ServletException, IOException {

        String authHeader = request.getHeader(AUTHORIZATION_HEADER);

        if (authHeader != null && authHeader.startsWith(BEARER_PREFIX)) {
            String token = authHeader.substring(BEARER_PREFIX.length());

            try {
                if (jwtService.validateToken(token)) {
                    UUID accountId = jwtService.getAccountIdFromToken(token);
                    Integer tokenVersion = jwtService.extractTokenVersion(token);

                    // Validate token_version against database for immediate invalidation (NFR-D01-06)
                    AccountEntity account = accountRepository.findById(accountId).orElse(null);
                    if (account == null || !account.getTokenVersion().equals(tokenVersion)) {
                        log.debug("JWT token_version mismatch for account: {}", accountId);
                        // Don't set authentication - let the entry point handle 401
                        filterChain.doFilter(request, response);
                        return;
                    }

                    String role = jwtService.getRoleFromToken(token);
                    String email = jwtService.getEmailFromToken(token);

                    var authorities = List.of(new SimpleGrantedAuthority("ROLE_" + role));

                    var authentication = new UsernamePasswordAuthenticationToken(
                            accountId, null, authorities
                    );

                    // Store email in details for potential audit/logging
                    authentication.setDetails(email);

                    SecurityContextHolder.getContext().setAuthentication(authentication);

                    log.debug("JWT authentication successful for account: {}", accountId);
                } else {
                    log.debug("JWT validation failed for token");
                }
            } catch (Exception e) {
                log.debug("JWT authentication error: {}", e.getMessage());
                // Don't set authentication - let the entry point handle 401
            }
        }

        filterChain.doFilter(request, response);
    }

    @Override
    protected boolean shouldNotFilter(@NonNull HttpServletRequest request) {
        String path = request.getServletPath();
        return path.equals("/api/auth/login") || path.equals("/api/health");
    }
}