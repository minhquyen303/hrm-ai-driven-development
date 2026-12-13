package com.hrm.authentication.exception;

import org.springframework.http.HttpStatus;

public class ValidationException extends HrmException {

    public ValidationException(String message) {
        super(message, "https://api.hrm.local/errors/validation-failed", HttpStatus.BAD_REQUEST.value());
    }
}