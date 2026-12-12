package com.hrm.authentication.exception;

import com.hrm.authentication.dto.ErrorResponse;
import jakarta.servlet.http.HttpServletRequest;
import lombok.extern.slf4j.Slf4j;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;

import java.time.Instant;
import java.util.UUID;

@RestControllerAdvice
@Slf4j
public class GlobalExceptionHandler {

    @ExceptionHandler(HrmException.class)
    public ResponseEntity<ErrorResponse> handleHrmException(HrmException ex, HttpServletRequest request) {
        log.debug("Handling HrmException: {} - {}", ex.getHttpStatus(), ex.getMessage());

        String type = "https://api.hrm.local/errors/" + ex.getErrorCode().toLowerCase().replace('_', '-');
        String title = ex.getErrorCode().replace('_', ' ');

        ErrorResponse response = ErrorResponse.builder()
                .type(type)
                .title(title)
                .status(ex.getHttpStatus())
                .detail(ex.getMessage())
                .instance(request.getRequestURI())
                .timestamp(Instant.now())
                .traceId(UUID.randomUUID().toString())
                .build();

        return ResponseEntity.status(ex.getHttpStatus()).body(response);
    }

    @ExceptionHandler(Exception.class)
    public ResponseEntity<ErrorResponse> handleGenericException(Exception ex, HttpServletRequest request) {
        log.error("Unexpected error: {}", ex.getMessage(), ex);

        ErrorResponse response = ErrorResponse.builder()
                .type("https://api.hrm.local/errors/internal")
                .title("Internal Server Error")
                .status(HttpStatus.INTERNAL_SERVER_ERROR.value())
                .detail("An unexpected error occurred")
                .instance(request.getRequestURI())
                .timestamp(Instant.now())
                .traceId(UUID.randomUUID().toString())
                .build();

        return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR).body(response);
    }
}