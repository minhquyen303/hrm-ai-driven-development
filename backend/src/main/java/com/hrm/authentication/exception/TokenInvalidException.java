package com.hrm.authentication.exception;

import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.ResponseStatus;

@ResponseStatus(HttpStatus.UNAUTHORIZED)
public class TokenInvalidException extends AuthZException {

    public TokenInvalidException(String message) {
        super(message, "https://api.hrm.local/errors/token-invalid", HttpStatus.UNAUTHORIZED.value());
    }

    public TokenInvalidException() {
        this("Token has been invalidated");
    }
}