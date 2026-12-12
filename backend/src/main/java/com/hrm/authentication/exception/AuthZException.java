package com.hrm.authentication.exception;

import org.springframework.http.HttpStatus;

public abstract class AuthZException extends HrmException {

    protected AuthZException(String message, String errorCode, int httpStatus) {
        super(message, errorCode, httpStatus);
    }
}