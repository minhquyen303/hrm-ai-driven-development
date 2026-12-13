package com.hrm.platform.health;

import com.hrm.authentication.service.DemoSeedService;
import com.hrm.authentication.repository.AccountRepository;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.test.util.ReflectionTestUtils;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.http.MediaType;
import java.util.UUID;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import org.flywaydb.core.Flyway;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.AutoConfigureMockMvc;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.test.web.servlet.MockMvc;

import static org.assertj.core.api.Assertions.assertThat;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.*;

@SpringBootTest
@AutoConfigureMockMvc
class PostgresHealthIT {
    @Autowired JdbcTemplate jdbc;
    @Autowired Flyway flyway;
    @Autowired MockMvc mvc;
    @Autowired AccountRepository accounts;
    @Autowired PasswordEncoder encoder;

    @Test
    void postgresIsReachableAndFlywayApplied() {
        assertThat(jdbc.queryForObject("SELECT 1", Integer.class)).isEqualTo(1);
        flyway.validate();
        assertThat(flyway.info().applied()).hasSize(4);
        assertThat(flyway.info().current().getVersion().getVersion()).isEqualTo("4");
        assertThat(jdbc.queryForObject("SELECT count(*) FROM flyway_schema_history WHERE version = '4' AND success", Integer.class)).isEqualTo(1);
    }

    @Test
    void businessTablesExist() {
        assertThat(jdbc.queryForList("SELECT table_name FROM information_schema.tables WHERE table_schema = 'public' ORDER BY table_name", String.class))
                .containsExactly("accounts", "audit_logs", "flyway_schema_history");
    }

    @Test
    void realApplicationReadinessAndSecurity() throws Exception {
        mvc.perform(get("/api/health")).andExpect(status().isOk())
                .andExpect(content().json("{\"status\":\"UP\"}", true));
        mvc.perform(get("/api/employees")).andExpect(status().isUnauthorized());
        mvc.perform(get("/actuator/health")).andExpect(status().isUnauthorized());
    }
    @Test
    @Transactional
    void demoLoginWorksAndRestartPreservesRealPasswords() throws Exception {
        // DD: BD-D01-FN-07 / DD-D01-AUTH-SEC; synthetic credentials only.
        DemoSeedService seed = new DemoSeedService(accounts, encoder);
        ReflectionTestUtils.setField(seed, "enabled", true);
        String password = UUID.randomUUID().toString();
        for (String role : new String[]{"admin", "manager", "employee"}) {
            ReflectionTestUtils.setField(seed, role + "Email", role + "@demo");
            ReflectionTestUtils.setField(seed, role + "Password", password);
        }
        seed.run();
        for (String role : new String[]{"admin", "manager", "employee"}) {
            mvc.perform(post("/api/auth/login").contentType(MediaType.APPLICATION_JSON)
                    .content("{\"email\":\"" + role + "@demo\",\"password\":\"" + password + "\"}"))
                    .andExpect(status().isOk()).andExpect(jsonPath("$.accessToken").isNotEmpty());
        }
        String originalHash = accounts.findByEmail("admin@demo").orElseThrow().getPasswordHash();
        for (String role : new String[]{"admin", "manager", "employee"}) {
            ReflectionTestUtils.setField(seed, role + "Password", UUID.randomUUID().toString());
        }
        seed.run(); // Startup runner invoked again, as on restart.
        assertThat(accounts.findByEmail("admin@demo").orElseThrow().getPasswordHash()).isEqualTo(originalHash);
        mvc.perform(post("/api/auth/login").contentType(MediaType.APPLICATION_JSON)
                .content("{\"email\":\"admin@demo\",\"password\":\"" + password + "\"}"))
                .andExpect(status().isOk()).andExpect(jsonPath("$.accessToken").isNotEmpty());
    }

}
