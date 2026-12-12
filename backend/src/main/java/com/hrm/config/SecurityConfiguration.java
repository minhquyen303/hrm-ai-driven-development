package com.hrm.config;

import com.hrm.authentication.exception.LockedException;
import com.hrm.authentication.filter.JwtAuthenticationFilter;
import com.hrm.authentication.repository.AccountRepository;
import com.hrm.authentication.service.JwtService;
import jakarta.servlet.ServletException;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import lombok.RequiredArgsConstructor;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.http.HttpMethod;
import org.springframework.http.HttpStatus;
import org.springframework.security.config.annotation.web.builders.HttpSecurity;
import org.springframework.security.config.annotation.web.configurers.AbstractHttpConfigurer;
import org.springframework.security.config.http.SessionCreationPolicy;
import org.springframework.security.core.AuthenticationException;
import org.springframework.security.crypto.bcrypt.BCryptPasswordEncoder;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.security.web.AuthenticationEntryPoint;
import org.springframework.security.web.SecurityFilterChain;
import org.springframework.security.web.authentication.UsernamePasswordAuthenticationFilter;
import org.springframework.web.cors.CorsConfiguration;
import org.springframework.web.cors.CorsConfigurationSource;
import org.springframework.web.cors.UrlBasedCorsConfigurationSource;
import java.io.IOException;
import java.util.List;

@Configuration
@RequiredArgsConstructor
public class SecurityConfiguration {

    private final JwtService jwtService;
    private final AccountRepository accountRepository;

    @Bean
    PasswordEncoder passwordEncoder() {
        return new BCryptPasswordEncoder(12);
    }

    @Bean
    JwtAuthenticationFilter jwtAuthenticationFilter() {
        return new JwtAuthenticationFilter(jwtService, accountRepository);
    }

    @Bean
    RateLimitFilter rateLimitFilter() {
        return new RateLimitFilter();
    }

    /**
     * Trusted proxy configuration is handled via Spring Boot's server.tomcat.remoteip
     * properties in application.yml. This configures Tomcat's RemoteIpValve to
     * correctly extract client IP from X-Forwarded-For/X-Real-IP headers ONLY when
     * the request comes from a trusted proxy CIDR.
     *
     * Configuration in application.yml:
     * - server.tomcat.remoteip.remote-ip-header: X-Forwarded-For
     * - server.tomcat.remoteip.protocol-header: X-Forwarded-Proto
     * - server.tomcat.remoteip.internal-proxies: regex for trusted proxy CIDRs
     *
     * This replaces the need for a ForwardedHeaderFilter bean.
     * The RateLimitFilter uses request.getRemoteAddr() which will be correctly
     * populated by Tomcat's RemoteIpValve when trusted proxies are configured.
     */

    @Bean
    AuthenticationEntryPoint authenticationEntryPoint() {
        return (request, response, authException) -> {
            // Check the full exception chain for HrmException subclasses
            Throwable t = authException;
            while (t != null) {
                if (t instanceof com.hrm.authentication.exception.HrmException hrmEx) {
                    response.setStatus(hrmEx.getHttpStatus());
                    response.setContentType("application/json");
                    String type = "https://api.hrm.local/errors/" + hrmEx.getErrorCode().toLowerCase().replace('_', '-');
                    String title = hrmEx.getErrorCode().replace('_', ' ');
                    String detail = hrmEx.getMessage().replace("\"", "\\\"");
                    response.getWriter().write(
                        "{\"type\":\"" + type + "\",\"title\":\"" + title + "\"," +
                        "\"status\":" + hrmEx.getHttpStatus() + ",\"detail\":\"" + detail + "\"," +
                        "\"instance\":\"" + request.getRequestURI() + "\"}"
                    );
                    return;
                }
                t = t.getCause();
            }
            response.setStatus(HttpServletResponse.SC_UNAUTHORIZED);
        };
    }

    @Bean
    SecurityFilterChain securityFilterChain(HttpSecurity http) throws Exception {
        return http
                .cors(cors -> cors.configurationSource(corsConfigurationSource()))
                .csrf(AbstractHttpConfigurer::disable)
                .sessionManagement(session -> session.sessionCreationPolicy(SessionCreationPolicy.STATELESS))
                .formLogin(AbstractHttpConfigurer::disable)
                .httpBasic(AbstractHttpConfigurer::disable)
                .logout(AbstractHttpConfigurer::disable)
                .authorizeHttpRequests(authorize -> authorize
                        .requestMatchers(HttpMethod.POST, "/api/auth/login").permitAll()
                        .requestMatchers(HttpMethod.POST, "/api/auth/logout").authenticated()
                        .requestMatchers(HttpMethod.GET, "/api/auth/me").authenticated()
                        .requestMatchers(HttpMethod.GET, "/api/health").permitAll()
                        .anyRequest().denyAll())
                .addFilterBefore(jwtAuthenticationFilter(), UsernamePasswordAuthenticationFilter.class)
                .addFilterBefore(rateLimitFilter(), JwtAuthenticationFilter.class)
                .headers(headers -> headers
                        .contentTypeOptions(contentTypeOptions -> {})
                        .frameOptions(frameOptions -> frameOptions.deny())
                        .cacheControl(cache -> cache.disable())
                        .httpStrictTransportSecurity(hsts -> hsts
                                .includeSubDomains(true)
                                .maxAgeInSeconds(31536000)
                                .preload(true)
                        )
                )
                .exceptionHandling(exceptions -> exceptions
                        .authenticationEntryPoint(authenticationEntryPoint())
                        .accessDeniedHandler((request, response, exception) ->
                                response.setStatus(HttpServletResponse.SC_FORBIDDEN)))
                .build();
    }

    @Bean
    CorsConfigurationSource corsConfigurationSource() {
        CorsConfiguration config = new CorsConfiguration();
        config.setAllowedOrigins(List.of("http://localhost:3000"));
        config.setAllowedMethods(List.of("GET", "POST", "PUT", "DELETE", "OPTIONS"));
        config.setAllowedHeaders(List.of("Authorization", "Content-Type", "X-Request-ID"));
        config.setAllowCredentials(true);
        config.setMaxAge(3600L);

        UrlBasedCorsConfigurationSource source = new UrlBasedCorsConfigurationSource();
        source.registerCorsConfiguration("/**", config);
        return source;
    }
}