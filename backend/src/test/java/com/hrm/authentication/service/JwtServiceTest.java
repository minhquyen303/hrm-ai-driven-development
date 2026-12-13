package com.hrm.authentication.service;

import com.hrm.authentication.entity.AccountEntity;
import io.jsonwebtoken.security.WeakKeyException;
import org.junit.jupiter.api.Test;
import java.util.UUID;
import static org.assertj.core.api.Assertions.*;

// DD: DD-D01-AUTH-SEC; signing key required; Login JWT remains usable.
class JwtServiceTest {
    @Test
    void should_rejectMissingOrWeakSigningKey() {
        assertThatIllegalStateException().isThrownBy(() -> new JwtService(null));
        assertThatIllegalStateException().isThrownBy(() -> new JwtService("  "));
        assertThatExceptionOfType(WeakKeyException.class).isThrownBy(() -> new JwtService("short"));
    }

    @Test
    void should_validateLoginToken_when_signingKeyConfigured() {
        JwtService jwt = new JwtService(UUID.randomUUID().toString());
        AccountEntity account = AccountEntity.builder().id(UUID.randomUUID())
                .email("admin@demo").role("ADMIN").tokenVersion(3).build();
        String token = jwt.createToken(account);
        assertThat(jwt.validateToken(token)).isTrue();
        assertThat(jwt.extractAccountId(token)).isEqualTo(account.getId());
        assertThat(jwt.extractTokenVersion(token)).isEqualTo(3);
        assertThat(new JwtService(UUID.randomUUID().toString()).validateToken(token)).isFalse();
    }
}
