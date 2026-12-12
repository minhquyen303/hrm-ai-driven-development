// DD-D01-FE-02: AuthContext (React Context + Hook)
// Global authentication state management with in-memory token storage

import { createContext, useContext, useState, useEffect, type ReactNode, useCallback, useMemo, useRef } from 'react';
import axios, { type AxiosError, type AxiosInstance } from 'axios';
import { TokenStorage } from '../services/tokenStorage';

export interface AccountInfo {
  id: string;
  email: string;
  role: string;
  status: string;
  employeeId: string | null;
}

export interface LoginRequest {
  email: string;
  password: string;
}

export interface LoginResponse {
  accessToken: string;
  tokenType: string;
  expiresIn: number;
  account: AccountInfo;
}

interface AuthContextType {
  token: string | null;
  account: AccountInfo | null;
  isAuthenticated: boolean;
  loading: boolean;
  login: (email: string, password: string) => Promise<AccountInfo>;
  logout: () => Promise<void>;
  getToken: () => string | null;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

const API_BASE = import.meta.env.VITE_API_BASE || '';

export function AuthProvider({ children }: { children: ReactNode }) {
  const [token, setToken] = useState<string | null>(() => TokenStorage.getToken());
  const [account, setAccount] = useState<AccountInfo | null>(null);
  const [loading, setLoading] = useState<boolean>(true);

  const isAuthenticated = token !== null && account !== null;

  // Ref for apiClient to be accessible in interceptor setup effect
  const apiClientRef = useRef<AxiosInstance | null>(null);

  // Ref for logoutInternal to break circular dependency with apiClient interceptor
  const logoutInternalRef = useRef<(() => Promise<void>) | null>(null);

  // Memoize apiClient creation (without interceptors)
  const apiClient = useMemo(() => {
    return axios.create({
      baseURL: API_BASE,
      headers: { 'Content-Type': 'application/json' }
    });
  }, []);

  // Store apiClient in ref for interceptor setup
  useEffect(() => {
    apiClientRef.current = apiClient;
  }, [apiClient]);

  // Set up interceptors in effect (runs after render, not during)
  useEffect(() => {
    const client = apiClientRef.current;
    if (!client) return;

    // Request interceptor: attach JWT token
    const requestInterceptor = client.interceptors.request.use((config) => {
      const t = TokenStorage.getToken();
      if (t) {
        config.headers.Authorization = `Bearer ${t}`;
      }
      return config;
    });

    // Response interceptor: handle 401
    const responseInterceptor = client.interceptors.response.use(
      (response) => response,
      async (error: AxiosError) => {
        if (error.response?.status === 401) {
          await logoutInternalRef.current?.();
          // Use assign to avoid ESLint immutability error on window.location.href
          window.location.assign('/login');
        }
        return Promise.reject(error);
      }
    );

    // Cleanup interceptors on unmount
    return () => {
      client.interceptors.request.eject(requestInterceptor);
      client.interceptors.response.eject(responseInterceptor);
    };
  }, []);

  // On mount: validate existing token and fetch account
  useEffect(() => {
    const initAuth = async () => {
      const storedToken = TokenStorage.getToken();
      if (storedToken && apiClientRef.current) {
        try {
          const response = await apiClientRef.current.get<AccountInfo>('/api/auth/me');
          setAccount(response.data);
          setToken(storedToken);
        } catch {
          // Token invalid or expired
          TokenStorage.clearToken();
          setToken(null);
          setAccount(null);
        }
      }
      setLoading(false);
    };
    initAuth();
  }, []);

  const login = useCallback(async (email: string, password: string): Promise<AccountInfo> => {
    const client = apiClientRef.current;
    if (!client) throw new Error('API client not initialized');
    const response = await client.post<LoginResponse>('/api/auth/login', { email, password });
    const { accessToken, account: accountInfo } = response.data;
    TokenStorage.setToken(accessToken);
    setToken(accessToken);
    setAccount(accountInfo);
    return accountInfo;
  }, []);

  const logoutInternal = useCallback(async () => {
    const t = TokenStorage.getToken();
    if (t && apiClientRef.current) {
      try {
        await apiClientRef.current.post('/api/auth/logout');
      } catch {
        // Ignore logout API errors
      }
    }
    TokenStorage.clearToken();
    setToken(null);
    setAccount(null);
  }, []);

  // Update ref after logoutInternal is defined (in effect to avoid render-time update)
  useEffect(() => {
    logoutInternalRef.current = logoutInternal;
  }, [logoutInternal]);

  const logout = useCallback(async () => {
    await logoutInternal();
    window.location.assign('/login');
  }, [logoutInternal]);

  const getToken = useCallback((): string | null => TokenStorage.getToken(), []);

  return (
    <AuthContext.Provider value={{ token, account, isAuthenticated, loading, login, logout, getToken }}>
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth(): AuthContextType {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
}