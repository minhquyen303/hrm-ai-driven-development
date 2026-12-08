package com.hrm.platform.health;

import com.hrm.config.SecurityConfiguration;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.actuate.health.Health;
import org.springframework.boot.actuate.health.HealthEndpoint;
import org.springframework.boot.test.autoconfigure.web.servlet.WebMvcTest;
import org.springframework.boot.autoconfigure.security.servlet.UserDetailsServiceAutoConfiguration;
import org.springframework.context.annotation.Import;
import org.springframework.test.context.bean.override.mockito.MockitoBean;
import org.springframework.test.web.servlet.MockMvc;

import static org.mockito.BDDMockito.given;
import static org.springframework.security.test.web.servlet.request.SecurityMockMvcRequestPostProcessors.csrf;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.*;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.*;

@WebMvcTest(controllers = HealthController.class, excludeAutoConfiguration = UserDetailsServiceAutoConfiguration.class, properties = "debug=false")
@Import(SecurityConfiguration.class)
class HealthControllerTest {
    @Autowired MockMvc mvc;
    @MockitoBean HealthEndpoint healthEndpoint;

    @Test
    void anonymousHealthIsUpWithoutDetails() throws Exception {
        given(healthEndpoint.health()).willReturn(Health.up().withDetail("internal", "not-for-clients").build());
        mvc.perform(get("/api/health"))
                .andExpect(status().isOk())
                .andExpect(content().json("{\"status\":\"UP\"}", true));
    }

    @Test
    void unavailableDependencyReturnsServiceUnavailableWithoutDetails() throws Exception {
        given(healthEndpoint.health()).willReturn(Health.down().withDetail("internal", "not-for-clients").build());
        mvc.perform(get("/api/health"))
                .andExpect(status().isServiceUnavailable())
                .andExpect(content().json("{\"status\":\"DOWN\"}", true));
    }

    @Test
    void otherPathsAndMethodsAreDenied() throws Exception {
        for (String path : new String[]{"/api/employees", "/actuator/health", "/actuator", "/login", "/api/health/"}) {
            mvc.perform(get(path)).andExpect(status().isForbidden());
        }
        mvc.perform(post("/api/health").with(csrf())).andExpect(status().isForbidden());
        mvc.perform(head("/api/health")).andExpect(status().isForbidden());
        mvc.perform(options("/api/health")).andExpect(status().isForbidden());
    }

    // TC-CI-06: Intentional test failure for CI validation
    @Test
    void failsIntentionallyForCIValidation() {
        org.junit.jupiter.api.Assertions.assertTrue(false, "Intentional failure for TC-CI-06");
    }
}
