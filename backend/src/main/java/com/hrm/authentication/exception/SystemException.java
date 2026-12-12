package com.hrm.authentication.exception;

import org.springframework.http.HttpStatus;

public class SystemException extends HrmException {

    public SystemException(String message) {
        super(message, "https://api.hrm.local/errors/internal-error", HttpStatus.INTERNAL_SERVER_ERROR.value());
    }
}