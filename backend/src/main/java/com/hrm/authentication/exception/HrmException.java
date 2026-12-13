package com.hrm.authentication.exception;

import lombok.Getter;

@Getter
public abstract class HrmException extends RuntimeException {

    private final String errorCode;
    private final int httpStatus;

    protected HrmException(String message, String errorCode, int httpStatus) {
        super(message);
        this.errorCode = errorCode;
        this.httpStatus = httpStatus;
    }
}