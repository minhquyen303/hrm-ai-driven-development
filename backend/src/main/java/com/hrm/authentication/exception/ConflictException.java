package com.hrm.authentication.exception;

import org.springframework.http.HttpStatus;

public class ConflictException extends HrmException {

    public ConflictException(String message) {
        super(message, "https://api.hrm.local/errors/resource-conflict", HttpStatus.CONFLICT.value());
    }
}