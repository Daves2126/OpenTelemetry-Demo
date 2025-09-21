package com.daves.products.api.exception;

import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.ControllerAdvice;
import org.springframework.web.bind.annotation.ExceptionHandler;
import java.util.HashMap;
import java.util.Map;

@ControllerAdvice
public class GlobalExceptionHandler {
    @ExceptionHandler(InsufficientProductQuantityException.class)
    public ResponseEntity<Map<String, String>> handleInsufficientProductQuantity(InsufficientProductQuantityException ex) {
        Map<String, String> body = new HashMap<>();
        body.put("reason", ex.getMessage());
        return ResponseEntity.status(HttpStatus.BAD_REQUEST).body(body);
    }
}
