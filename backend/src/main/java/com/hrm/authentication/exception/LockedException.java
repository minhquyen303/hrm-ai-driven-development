package com.hrm.authentication.exception;

import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.ResponseStatus;

@ResponseStatus(HttpStatus.LOCKED)
public class LockedException extends AuthZException {

    public LockedException(String message) {
        super(message, "https://api.hrm.local/errors/account-locked", HttpStatus.LOCKED.value());
    }

    public LockedException() {
        this("Account locked due to 5 failed attempts");
    }
}