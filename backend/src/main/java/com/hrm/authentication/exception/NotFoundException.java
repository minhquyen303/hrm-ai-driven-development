package com.hrm.authentication.exception;

import org.springframework.http.HttpStatus;

public class NotFoundException extends HrmException {

    public NotFoundException(String message) {
        super(message, "https://api.hrm.local/errors/resource-not-found", HttpStatus.NOT_FOUND.value());
    }
}