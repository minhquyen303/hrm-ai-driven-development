package com.hrm.authentication.service;

import com.hrm.authentication.entity.AccountEntity;
import com.hrm.authentication.repository.AccountRepository;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.test.util.ReflectionTestUtils;
import java.util.Optional;
import java.util.UUID;
import static org.assertj.core.api.Assertions.*;
import static org.mockito.Mockito.*;

// DD: BD-D01-FN-07; WP3.3 explicit opt-in and preserve-existing contract.
class DemoSeedServiceTest {
    private final AccountRepository repository = mock(AccountRepository.class);
    private final PasswordEncoder encoder = mock(PasswordEncoder.class);
    private final DemoSeedService service = new DemoSeedService(repository, encoder);

    @BeforeEach
    void configure() {
        for (String role : new String[]{"admin", "manager", "employee"}) {
            ReflectionTestUtils.setField(service, role + "Email", role + "@demo");
            ReflectionTestUtils.setField(service, role + "Password", "");
        }
    }

    @Test
    void should_doNothing_when_seedDisabled() {
        service.run();
        verifyNoInteractions(repository, encoder);
    }

    @Test
    void should_preserveAllState_when_accountExists() {
        ReflectionTestUtils.setField(service, "enabled", true);
        AccountEntity existing = AccountEntity.builder().id(UUID.randomUUID())
                .passwordHash("existing-hash").role("EMPLOYEE").status("INACTIVE")
                .tokenVersion(9).failedLoginCount(4).build();
        when(repository.findByEmail(anyString())).thenReturn(Optional.of(existing));
        service.run();
        assertThat(existing.getPasswordHash()).isEqualTo("existing-hash");
        assertThat(existing.getRole()).isEqualTo("EMPLOYEE");
        assertThat(existing.getStatus()).isEqualTo("INACTIVE");
        assertThat(existing.getTokenVersion()).isEqualTo(9);
        assertThat(existing.getFailedLoginCount()).isEqualTo(4);
        verify(repository, never()).save(any());
        verifyNoInteractions(encoder);
    }

    @Test
    void should_rejectMissingPassword_when_newAccountRequired() {
        ReflectionTestUtils.setField(service, "enabled", true);
        when(repository.findByEmail(anyString())).thenReturn(Optional.empty());
        assertThatIllegalStateException().isThrownBy(service::run)
                .withMessageContaining("environment");
        verify(repository, never()).save(any());
        verifyNoInteractions(encoder);
    }

    @Test
    void should_createMissingAccount_when_envPasswordSupplied() {
        ReflectionTestUtils.setField(service, "enabled", true);
        String password = UUID.randomUUID().toString();
        ReflectionTestUtils.setField(service, "adminPassword", password);
        when(repository.findByEmail("admin@demo")).thenReturn(Optional.empty());
        when(repository.findByEmail("manager@demo")).thenReturn(Optional.of(new AccountEntity()));
        when(repository.findByEmail("employee@demo")).thenReturn(Optional.of(new AccountEntity()));
        when(encoder.encode(password)).thenReturn("encoded-hash");
        service.run();
        verify(repository).save(argThat(a -> a.getEmail().equals("admin@demo")
                && a.getPasswordHash().equals("encoded-hash") && a.getRole().equals("ADMIN")
                && a.getStatus().equals("ACTIVE") && a.getTokenVersion() == 0));
    }
    @Test
    void should_initializeOnlyCanonicalPlaceholder_when_seedEnabled() {
        ReflectionTestUtils.setField(service, "enabled", true);
        String placeholder = "$2a$12$R.9u4qKx2g1y3z5w6v7u8u9u9u9u9u9u9u9u9u9u9u9u9u9u9u9u9";
        AccountEntity demo = AccountEntity.builder().passwordHash(placeholder)
                .role("ADMIN").status("INACTIVE").tokenVersion(5).build();
        AccountEntity other = AccountEntity.builder().passwordHash(placeholder).build();
        String password = UUID.randomUUID().toString();
        ReflectionTestUtils.setField(service, "adminPassword", password);
        ReflectionTestUtils.setField(service, "managerEmail", "other@demo");
        when(repository.findByEmail("admin@demo")).thenReturn(Optional.of(demo));
        when(repository.findByEmail("other@demo")).thenReturn(Optional.of(other));
        when(repository.findByEmail("employee@demo")).thenReturn(Optional.of(new AccountEntity()));
        when(encoder.encode(password)).thenReturn("real-hash");
        service.run();
        assertThat(demo.getPasswordHash()).isEqualTo("real-hash");
        assertThat(demo.getStatus()).isEqualTo("INACTIVE");
        assertThat(demo.getTokenVersion()).isEqualTo(5);
        assertThat(other.getPasswordHash()).isEqualTo(placeholder);
        ReflectionTestUtils.setField(service, "adminPassword", UUID.randomUUID().toString());
        service.run();
        verify(repository, times(1)).save(demo);
        verify(encoder, times(1)).encode(password);
    }

}
