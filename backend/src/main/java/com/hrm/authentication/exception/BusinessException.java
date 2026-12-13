package com.hrm.authentication.exception;

import org.springframework.http.HttpStatus;

public class BusinessException extends HrmException {

    public BusinessException(String message) {
        super(message, "https://api.hrm.local/errors/business-rule-violation", HttpStatus.BAD_REQUEST.value());
    }
}