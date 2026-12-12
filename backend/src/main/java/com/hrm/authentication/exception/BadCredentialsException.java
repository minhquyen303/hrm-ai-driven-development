package com.hrm.authentication.exception;

import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.ResponseStatus;

@ResponseStatus(HttpStatus.UNAUTHORIZED)
public class BadCredentialsException extends AuthZException {

    public BadCredentialsException(String message) {
        super(message, "https://api.hrm.local/errors/bad-credentials", HttpStatus.UNAUTHORIZED.value());
    }

    public BadCredentialsException() {
        this("Invalid email or password");
    }
}