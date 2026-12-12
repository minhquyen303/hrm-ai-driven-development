package com.hrm.authentication.controller;

import com.hrm.authentication.dto.AccountResponse;
import com.hrm.authentication.dto.ErrorResponse;
import com.hrm.authentication.dto.LoginRequest;
import com.hrm.authentication.dto.LoginResponse;
import com.hrm.authentication.exception.LockedException;
import com.hrm.authentication.service.AuthService;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.validation.Valid;
import lombok.RequiredArgsConstructor;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.security.core.annotation.AuthenticationPrincipal;
import org.springframework.web.bind.annotation.*;

import java.time.Instant;
import java.util.UUID;

@RestController
@RequestMapping("/api/auth")
@RequiredArgsConstructor
public class AuthController {

    private final AuthService authService;

    @PostMapping("/login")
    public ResponseEntity<LoginResponse> login(@Valid @RequestBody LoginRequest request,
                                                HttpServletRequest httpRequest) {
        LoginResponse response = authService.login(request, httpRequest);
        return ResponseEntity.ok(response);
    }

    @PostMapping("/logout")
    public ResponseEntity<Void> logout(@AuthenticationPrincipal UUID accountId,
                                        HttpServletRequest httpRequest) {
        authService.logout(accountId, httpRequest);
        return ResponseEntity.ok().build();
    }

    @GetMapping("/me")
    public ResponseEntity<AccountResponse> getCurrentUser(@AuthenticationPrincipal UUID accountId) {
        AccountResponse response = authService.getCurrentUser(accountId);
        return ResponseEntity.ok(response);
    }

    @ExceptionHandler(LockedException.class)
    public ResponseEntity<ErrorResponse> handleLockedException(LockedException ex, HttpServletRequest request) {
        ErrorResponse response = ErrorResponse.builder()
                .type("https://api.hrm.local/errors/account-locked")
                .title("Account Locked")
                .status(HttpStatus.LOCKED.value())
                .detail(ex.getMessage())
                .instance(request.getRequestURI())
                .timestamp(Instant.now())
                .traceId(UUID.randomUUID().toString())
                .build();
        return ResponseEntity.status(HttpStatus.LOCKED).body(response);
    }
}