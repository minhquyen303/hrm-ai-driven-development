package com.hrm.config;

import io.github.bucket4j.Bucket;
import io.github.bucket4j.ConsumptionProbe;
import io.github.bucket4j.Bandwidth;
import io.github.bucket4j.Refill;
import jakarta.servlet.FilterChain;
import jakarta.servlet.ServletException;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import lombok.extern.slf4j.Slf4j;
import org.springframework.http.HttpMethod;
import org.springframework.http.HttpStatus;
import org.springframework.lang.NonNull;
import org.springframework.web.filter.OncePerRequestFilter;

import java.io.IOException;
import java.time.Duration;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.TimeUnit;

/**
 * Rate limiting filter for login endpoint (NFR-D01-07).
 * Limits POST /api/auth/login to 10 requests per minute per IP.
 *
 * IMPORTANT: Client IP extraction relies on Spring Security's ForwardedHeaderFilter
 * configured with trusted proxies. Do NOT trust X-Forwarded-For/X-Real-IP directly
 * as they can be spoofed by clients. The trusted proxy configuration must be set
 * in application.yml (server.forward-headers-strategy) or via ForwardedHeaderFilter
 * bean with known proxy IPs/CIDRs.
 */
@Slf4j
public class RateLimitFilter extends OncePerRequestFilter {

    private static final int MAX_REQUESTS_PER_MINUTE = 10;
    private final ConcurrentHashMap<String, Bucket> buckets = new ConcurrentHashMap<>();

    @Override
    protected void doFilterInternal(@NonNull HttpServletRequest request,
                                    @NonNull HttpServletResponse response,
                                    @NonNull FilterChain filterChain) throws ServletException, IOException {

        // Use request.getRemoteAddr() which is correctly populated by Spring Security's
        // ForwardedHeaderFilter when trusted proxies are configured.
        // Do NOT manually parse X-Forwarded-For or X-Real-IP headers — they are
        // already handled by the trusted proxy infrastructure.
        String clientIp = request.getRemoteAddr();
        Bucket bucket = buckets.computeIfAbsent(clientIp, k -> createBucket());

        ConsumptionProbe probe = bucket.tryConsumeAndReturnRemaining(1);

        if (probe.isConsumed()) {
            filterChain.doFilter(request, response);
        } else {
            long waitForRefill = probe.getNanosToWaitForRefill() / 1_000_000;
            log.warn("Rate limit exceeded for IP: {}, waitForRefill: {}ms", clientIp, waitForRefill);

            response.setStatus(HttpStatus.TOO_MANY_REQUESTS.value());
            response.setHeader("Retry-After", String.valueOf(TimeUnit.MILLISECONDS.toSeconds(waitForRefill)));
            response.setContentType("application/json");
            response.getWriter().write(
                "{\"type\":\"https://api.hrm.local/errors/rate-limit-exceeded\"," +
                "\"title\":\"Rate Limit Exceeded\"," +
                "\"status\":429," +
                "\"detail\":\"Too many login attempts. Please try again later.\"," +
                "\"instance\":\"" + request.getRequestURI() + "\"}"
            );
        }
    }

    @Override
    protected boolean shouldNotFilter(@NonNull HttpServletRequest request) {
        // Only rate limit POST /api/auth/login
        return !(HttpMethod.POST.matches(request.getMethod()) && "/api/auth/login".equals(request.getServletPath()));
    }

    private Bucket createBucket() {
        Bandwidth limit = Bandwidth.classic(
            MAX_REQUESTS_PER_MINUTE,
            Refill.greedy(MAX_REQUESTS_PER_MINUTE, Duration.ofMinutes(1))
        );
        return Bucket.builder()
            .addLimit(limit)
            .build();
    }
}