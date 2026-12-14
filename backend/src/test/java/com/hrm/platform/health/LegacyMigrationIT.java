package com.hrm.platform.health;

import org.flywaydb.core.Flyway;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.condition.EnabledIfEnvironmentVariable;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.jdbc.core.JdbcTemplate;

import static org.assertj.core.api.Assertions.assertThat;

/** Approved WP-B v0.1: use only an isolated restored/fresh legacy database. */
@EnabledIfEnvironmentVariable(named = "SPRING_PROFILES_ACTIVE", matches = "demo-legacy")
@SpringBootTest(properties = {"spring.profiles.active=demo-legacy", "demo.accounts.enabled=false"})
class LegacyMigrationIT {
    @Autowired JdbcTemplate jdbc;
    @Autowired Flyway flyway;

    @Test
    void legacyHistoryValidatesWithoutRepairAndSchemaMatches() {
        flyway.validate();
        assertThat(flyway.info().applied()).hasSize(4);
        assertThat(flyway.info().current().getVersion().getVersion()).isEqualTo("4");
        assertThat(jdbc.queryForObject("SELECT checksum FROM flyway_schema_history WHERE version='1' AND success", Integer.class))
                .isEqualTo(-1621213858);
        assertThat(jdbc.queryForObject("SELECT script FROM flyway_schema_history WHERE version='1'", String.class))
                .isEqualTo("V1__verify_migration_pipeline.sql");
        assertThat(jdbc.queryForList("SELECT table_name FROM information_schema.tables WHERE table_schema='public'", String.class))
                .contains("accounts", "audit_logs", "flyway_schema_history");
        assertThat(jdbc.queryForObject("SELECT count(*) FROM information_schema.columns WHERE table_schema='public' AND table_name='accounts' AND column_name='version'", Integer.class))
                .isEqualTo(1);
    }

    @Test
    void seedRemainsOptIn() {
        assertThat(jdbc.queryForObject("SELECT count(*) FROM accounts", Integer.class)).isZero();
        assertThat(jdbc.queryForObject("SELECT count(*) FROM audit_logs", Integer.class)).isZero();
    }
}

