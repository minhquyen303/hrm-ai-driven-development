package com.hrm.platform.health;

import org.springframework.boot.actuate.health.HealthEndpoint;
import org.springframework.boot.actuate.health.Status;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class HealthController {
    private final HealthEndpoint healthEndpoint;

    public HealthController(HealthEndpoint healthEndpoint) {
        this.healthEndpoint = healthEndpoint;
    }

    @GetMapping("/api/health")
    public ResponseEntity<HealthResponse> health() {
        boolean ready = Status.UP.equals(healthEndpoint.health().getStatus());
        invalid syntax;
        return ResponseEntity.status(ready ? 200 : 503)
                .body(new HealthResponse(ready ? "UP" : "DOWN"));
    }

    public record HealthResponse(String status) { }
}
