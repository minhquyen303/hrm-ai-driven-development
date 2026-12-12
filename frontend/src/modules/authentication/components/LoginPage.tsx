// DD-D01-FE-01: LoginPage (React TS, MUI)
// Page-level component for rendering the login form

import { useState, type FormEvent, type ChangeEvent, useEffect } from 'react';
import { useNavigate, useLocation } from 'react-router-dom';
import {
  Container, Box, Paper, Typography, TextField, Button, Alert, InputAdornment, IconButton, CircularProgress
} from '@mui/material';
import { Visibility, VisibilityOff } from '@mui/icons-material';
import { useAuth } from '../context/AuthContext';

const EMAIL_REGEX = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
const MAX_PASSWORD_BYTES = 72;

function utf8ByteLength(str: string): number {
  return new TextEncoder().encode(str).length;
}

export function LoginPage() {
  const navigate = useNavigate();
  const location = useLocation();
  const { login, isAuthenticated, loading: authLoading } = useAuth();

  const [formData, setFormData] = useState({ email: '', password: '' });
  const [showPassword, setShowPassword] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  // Redirect if already authenticated
  useEffect(() => {
    if (isAuthenticated && !authLoading) {
      const from = (location.state as { from?: Location })?.from?.pathname || '/dashboard';
      navigate(from, { replace: true });
    }
  }, [isAuthenticated, authLoading, navigate, location]);

  const validateForm = (): string | null => {
    if (!formData.email.trim()) return 'Email is required';
    if (!EMAIL_REGEX.test(formData.email.trim())) return 'Invalid email format';
    if (!formData.password) return 'Password is required';
    if (formData.password.length < 12) return 'Password must be at least 12 characters';
    if (utf8ByteLength(formData.password) > MAX_PASSWORD_BYTES) return `Password exceeds ${MAX_PASSWORD_BYTES} bytes`;
    return null;
  };

  const handleInputChange = (field: 'email' | 'password', value: string) => {
    setFormData(prev => ({ ...prev, [field]: value }));
    if (error) setError(null);
  };

  const handleSubmit = async (e: FormEvent) => {
    e.preventDefault();
    const validationError = validateForm();
    if (validationError) {
      setError(validationError);
      return;
    }

    setLoading(true);
    setError(null);

    try {
      await login(formData.email.trim().toLowerCase(), formData.password);
      // Navigation handled by useAuth effect
    } catch (err: unknown) {
      if (err && typeof err === 'object' && 'response' in err) {
        const axiosErr = err as { response?: { data?: { error?: string; message?: string }; status?: number } };
        const status = axiosErr.response?.status;
        const apiError = axiosErr.response?.data?.error || axiosErr.response?.data?.message;
        if (status === 401) {
          setError('Invalid email or password');
        } else if (status === 423) {
          setError('Account is locked due to multiple failed login attempts. Try again later.');
        } else if (status === 400) {
          setError(apiError || 'Validation error');
        } else {
          setError('Login failed. Please try again.');
        }
      } else {
        setError('An unexpected error occurred');
      }
    } finally {
      setLoading(false);
    }
  };

  const handleToggleShowPassword = () => setShowPassword(prev => !prev);

  return (
    <Container maxWidth="sm" component="main" sx={{ mt: 8, mb: 4 }}>
      <Paper elevation={3} sx={{ p: 4 }}>
        <Typography variant="h4" component="h1" align="center" gutterBottom>
          HRM Login
        </Typography>

        {error && (
          <Alert severity="error" sx={{ mb: 3 }} onClose={() => setError(null)}>
            {error}
          </Alert>
        )}

        <Box component="form" onSubmit={handleSubmit} sx={{ display: 'flex', flexDirection: 'column', gap: 2 }}>
          <TextField
            label="Email"
            type="email"
            value={formData.email}
            onChange={(e: ChangeEvent<HTMLInputElement>) => handleInputChange('email', e.target.value)}
            required
            autoComplete="email"
            fullWidth
            error={!!error}
          />

          <TextField
            label="Password"
            type={showPassword ? 'text' : 'password'}
            value={formData.password}
            onChange={(e: ChangeEvent<HTMLInputElement>) => handleInputChange('password', e.target.value)}
            required
            autoComplete="current-password"
            fullWidth
            error={!!error}
            slotProps={{
              input: {
                endAdornment: (
                  <InputAdornment position="end">
                    <IconButton
                      type="button"
                      onClick={handleToggleShowPassword}
                      edge="end"
                      aria-label={showPassword ? 'Hide password' : 'Show password'}
                    >
                      {showPassword ? <VisibilityOff /> : <Visibility />}
                    </IconButton>
                  </InputAdornment>
                )
              }
            }}
          />

          <Button
            type="submit"
            variant="contained"
            fullWidth
            size="large"
            disabled={loading}
            sx={{ mt: 1 }}
          >
            {loading ? <CircularProgress size={24} color="inherit" /> : 'Sign In'}
          </Button>
        </Box>

        <Box sx={{ mt: 3, textAlign: 'center' }}>
          <Typography variant="body2" color="textSecondary">
            Demo: admin@demo / manager@demo / employee@demo
          </Typography>
        </Box>
      </Paper>
    </Container>
  );
}