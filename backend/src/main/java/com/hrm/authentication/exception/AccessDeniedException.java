package com.hrm.authentication.exception;

import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.ResponseStatus;

@ResponseStatus(HttpStatus.FORBIDDEN)
public class AccessDeniedException extends AuthZException {

    public AccessDeniedException(String message) {
        super(message, "https://api.hrm.local/errors/access-denied", HttpStatus.FORBIDDEN.value());
    }

    public AccessDeniedException() {
        this("Insufficient permissions");
    }
}