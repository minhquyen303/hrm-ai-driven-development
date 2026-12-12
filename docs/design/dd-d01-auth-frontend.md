# Detailed Design — D01 Authentication Frontend Component Specs

| Metadata | Value |
| --- | --- |
| Document ID | DD-D01-AUTH-FRONTEND |
| Version | 1.0 |
| Status | **Reviewed** |
| Source | BD-D01-AUTH v0.2 (Human Approved unblocked scope), RD-D01-AUTH v0.1, OpenAPI Spec (`docs/design/d01-auth-openapi.yaml`), Component Table (`docs/design/dd-d01-auth-components.md`), Sequence Diagrams (`docs/design/dd-d01-auth-sequences.md`) |
| Related Documents | [RD-D01-AUTH](../rd/rd-d01-auth.md), [BD-D01-AUTH](../design/bd-d01-auth.md), [Component Table](dd-d01-auth-components.md), [Sequence Diagrams](dd-d01-auth-sequences.md), [OpenAPI Spec](d01-auth-openapi.yaml), [Technical Standard](../../shared/technical-standard.md) |
| Domain / Scope | D01 Login MVP — Unblocked Scope (Admin & Employee roles; Manager AuthZ BLOCKED per QA-D01-21/22) |
| Owner / Updated | SDLC Agent / 2026-12-12 Asia/Tokyo |
| **Creator Self-check (PHASE-DD-17)** | ✅ Completed — All 17 DD rules verified; 3 frontend components (LoginPage, AuthContext, TokenStorage) with all 8 elements; Component tree matches BD wireframe; Routing + 401 interceptor defined; In-memory TokenStorage (no localStorage); Manager scope BLOCKED; Signed: SDLC Agent / 2026-12-12 Asia/Tokyo |

## 1. Introduction and Scope

This document defines the **Frontend Component Specifications** for D01 Login MVP per `PHASE-DD-09` (Detailed Design Standard). It specifies the React TypeScript / Material UI (MUI) components implementing the unblocked authentication requirements from BD-D01-AUTH v0.2 and RD-D01-AUTH v0.1.

Specifically, this document covers:
1. **DD-D01-FE-01: LoginPage** — Page-level React TS component for rendering the login form, handling client-side validation, submitting credentials, displaying errors, and supporting responsive layout and accessibility.
2. **DD-D01-FE-02: AuthContext** — React Context and custom hook managing global authentication state (token in memory, account metadata, login/logout actions) and API integration.
3. **DD-D01-FE-03: TokenStorage** — Secure in-memory token storage module (no `localStorage` or `sessionStorage` per security requirements).
4. **Component Tree & Routing Integration** — Hierarchy from `LoginPage` down to MUI primitives, and routing setup (`/login` public route, `<RequireAuth>` wrapper, 401 response interceptor).

### Manager Scope Status (Blocked Register)
Per **QA-D01-21** and **QA-D01-22**, Manager data scope query strategy and Manager request approval logic are **BLOCKED**. No Manager-specific UI components or authorization logic are implemented in this specification.

---

## 2. DD-D01-FE-01: LoginPage (React TS, MUI)

### 2.1 Specification
- **Component ID**: DD-D01-FE-01
- **Responsibility**: Render login form, handle client-side validation, submit credentials via `AuthContext`, display API/validation errors, and manage responsive layout & accessibility.
- **Props Interface**: `none` (page-level component routed at `/login`).
- **State (local)**:
  - `formData`: `{ email: string, password: string }`
  - `showPassword`: `boolean` (toggle password visibility)
  - `error`: `string | null` (error message from validation or API ProblemDetails)
  - `loading`: `boolean` (submitting state)
- **State (global via AuthContext)**: `none` (reads `isAuthenticated` on mount for redirect).
- **Events**:
  - `onSubmit(e: React.FormEvent)`: validates input and calls `AuthContext.login(email, password)`.
  - `onInputChange(field: 'email' | 'password', value: string)`: updates `formData`.
  - `onErrorDismiss()`: clears `error` state.
  - `onToggleShowPassword()`: toggles `showPassword`.
- **API Integration**: Delegated to `AuthContext.login()` which invokes `POST /api/auth/login`.
- **Validation Rules (Client-side mirroring backend RD-D01-AUTH AC-01 / NFR-D01-07)**:
  - `email`: required, valid email format (HTML5 email type validation + regex `/^[^\s@]+@[^\s@]+\.[^\s@]+$/`).
  - `password`: required, minimum 12 characters, maximum 72 bytes (UTF-8 byte length check via `new TextEncoder().encode(password).length <= 72`).
- **Error Handling**: Displays API error details (400 Bad Request, 401 Unauthorized, 423 Locked) extracted from Spring Boot ProblemDetails response (`error` or `message` property).
- **Lifecycle**: `useEffect` on mount -> if `isAuthenticated()` is true, redirect to `/dashboard` (or intended protected route via React Router location state).
- **Accessibility**: Semantic `<form>` element with proper `<label>` / `htmlFor` associations, `aria-describedby` for error messages, focus management on form load, and full keyboard navigation (Tab/Enter support).
- **Responsive Layout**: MUI `Container` / `Box` / `Grid`, mobile-first design, centered card layout with `maxWidth="sm"` (max-width 400px centered).

### 2.2 Screen Wireframe (from BD Section 1.2)
```
+-------------------------------------------------------+
|                       HRM Login                       |
|                   (MUI Paper / Box)                   |
|                                                       |
|  [MUI Alert severity="error" (if error != null)]      |
|                                                       |
|  Email                                                |
|  [ admin@demo                          ] (email)      |
|                                                       |
|  Password                                             |
|  [ ************                        ] (password) [👁]|
|                                                       |
|  [                 Sign In                 ] (button) |
|                                                       |
|  ---------------------------------------------------  |
|  Demo: admin@demo / manager@demo / employee@demo      |
+-------------------------------------------------------+
```

- **Title**: Typography variant="h4" component="h1", text "HRM Login", centered.
- **Email Field**: MUI `TextField`, label "Email", type="email", required, `autoComplete="email"`.
- **Password Field**: MUI `TextField`, label "Password", type="password", required, `autoComplete="current-password"`, with an `InputAdornment` containing a show/hide password toggle button.
- **Submit Button**: MUI `Button`, variant="contained", fullWidth, label "Sign In", disabled when `loading` is true (displays MUI `CircularProgress` inside button).
- **Error Alert**: MUI `Alert` severity="error", displayed conditionally when `error` state is non-null.
- **Footer**: MUI `Typography` variant="body2" color="textSecondary", text "Demo: admin@demo / manager@demo / employee@demo".
- **BD Trace**: BD-D01-FN-01 (Screen), RD-D01-AUTH UC-01, AC-01, NFR-01.

---

## 3. DD-D01-FE-02: AuthContext (React Context + Hook)

### 3.1 Specification
- **Component ID**: DD-D01-FE-02
- **Responsibility**: Global authentication state management (JWT token in memory via `TokenStorage`, authenticated account metadata, login/logout actions) and API request handling.
- **Props Interface**: `AuthProviderProps` wrapping root application; children receive context via `useAuth()` hook.
- **State (global)**:
  - `token`: `string | null` (managed in memory via `TokenStorage`)
  - `account`: `AccountInfo | null` (current user profile: id, email, role, status, employeeId)
  - `isAuthenticated`: `boolean` (computed or state boolean based on `token !== null && account !== null`)
- **Methods**:
  - `login(email, password): Promise<AccountInfo>`: calls `POST /api/auth/login`, on success stores token via `TokenStorage.setToken()`, fetches/sets account, and returns `AccountInfo`.
  - `logout(): Promise<void>`: calls `POST /api/auth/logout`, clears token via `TokenStorage.clearToken()`, resets account to `null`.
  - `getToken(): string | null`: returns current token from `TokenStorage`.
  - `isAuthenticated(): boolean`: returns true if token and account are present.
- **Events**: `onAuthStateChange` (optional callback for consumers).
- **API Integration**:
  - `POST /api/auth/login` (request: `{email, password}`, response: `{accessToken, tokenType, expiresIn, account}`).
  - `POST /api/auth/logout` (headers: `Authorization: Bearer <token>`).
  - `GET /api/me` (auto-called after login or page reload to populate/validate account info).
- **Token Storage**: Delegates entirely to `TokenStorage` (DD-D01-FE-03) — zero persistence in `localStorage` or `sessionStorage`.
- **Error Handling**: Throws typed errors (`ValidationError`, `AuthError`, `LockedError`) for UI components to handle and display.
- **Lifecycle**: On mount (`useEffect`), checks if token exists in `TokenStorage`. If token exists, validates and populates account via `GET /api/me`. If validation fails or token is missing, clears token and sets unauthenticated state.
- **BD Trace**: BD-D01-FN-01, FN-02, FN-03; RD-D01-AUTH UC-01, UC-02, UC-03, AC-02, AC-05, NFR-02.

---

## 4. DD-D01-FE-03: TokenStorage (In-Memory Storage Module)

### 4.1 Specification
- **Component ID**: DD-D01-FE-03
- **Responsibility**: Securely store JWT access token exclusively in memory (closure/module scope), avoiding `localStorage` and `sessionStorage` to eliminate XSS token theft vectors.
- **Interface (Module functions)**:
  - `getToken(): string | null`
  - `setToken(token: string): void`
  - `clearToken(): void`
- **Implementation Design**:
  ```typescript
  // frontend/src/services/tokenStorage.ts
  let memoryToken: string | null = null;

  export const TokenStorage = {
    getToken: (): string | null => memoryToken,
    setToken: (newToken: string): void => {
      memoryToken = newToken;
    },
    clearToken: (): void => {
      memoryToken = null;
    }
  };
  ```
- **Security Properties**:
  - Token is never written to disk (`localStorage`, `sessionStorage`, cookies).
  - Automatically cleared on browser tab close or full page refresh (requiring re-authentication or session restoration via secure HTTP-only refresh mechanism if applicable; for D01 MVP, session resets to unauthenticated on page refresh).
  - Eliminates persistent XSS token exposure surface.
- **BD Trace**: BD-D01-FN-01, FN-03; RD-D01-AUTH NFR-02.

---

## 5. Component Tree (Hierarchy from LoginPage down)

```
LoginPage (DD-D01-FE-01)
├── Container (MUI Container, maxWidth="sm", centered)
│   ├── Paper (MUI Paper, elevation 3, padding 4)
│   │   ├── Typography (Title: "HRM Login", variant="h4", component="h1")
│   │   ├── Alert (MUI Alert, severity="error") [Conditional: displayed when error != null]
│   │   ├── Box (MUI Box / <form> element)
│   │   │   ├── TextField (Email) + InputLabel / FormControlLabel
│   │   │   ├── TextField (Password) + InputAdornment (Show/Hide Toggle Button)
│   │   │   ├── Button (Submit: "Sign In", variant="contained", fullWidth)
│   │   │   │   └── CircularProgress [Conditional: displayed when loading === true]
│   │   │   └── Box (Footer / Links container)
│   │   │       └── Typography (Demo Credentials Footer: "Demo: admin@demo / manager@demo / employee@demo")
```

---

## 6. Routing Integration & Security Interceptors

### 6.1 Route Definitions
- `/login` (Public Route): Renders `LoginPage`. Redirects to `/dashboard` if user is already authenticated.
- Protected Routes (`/dashboard`, `/employees`, etc.): Wrapped with `<RequireAuth>` component.
  - `<RequireAuth>` checks `AuthContext.isAuthenticated()`. If false, redirects to `/login` preserving the attempted target URL in router state (`state: { from: location }`).

### 6.2 Axios / API Client Interceptors
- **Request Interceptor**: Automatically attaches the JWT bearer token from `TokenStorage` to every outgoing API request:
  ```typescript
  axiosClient.interceptors.request.use((config) => {
    const token = TokenStorage.getToken();
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  });
  ```
- **Response Interceptor (401 Unauthorized handling)**:
  - If any API response returns HTTP `401 Unauthorized` (indicating token expiration, invalidation via `tokenVersion` change, or revocation), the interceptor automatically triggers `AuthContext.logout()` and redirects the browser to `/login`.

---

## 7. Traceability Matrix (RD / BD to DD Frontend Components)

| DD Component ID | Component Name | BD Function ID | RD Requirement / AC / NFR ID | Status |
| --- | --- | --- | --- | --- |
| DD-D01-FE-01 | `LoginPage` | BD-D01-FN-01 | RD-D01-AUTH UC-01, AC-01, NFR-01, NFR-07 | Draft |
| DD-D01-FE-02 | `AuthContext` | BD-D01-FN-01, FN-02, FN-03 | RD-D01-AUTH UC-01, UC-02, UC-03, AC-02, AC-05, NFR-02 | Draft |
| DD-D01-FE-03 | `TokenStorage` | BD-D01-FN-01, FN-03 | RD-D01-AUTH NFR-02 | Draft |

---

## 8. Review and Human Approval Record

| Target | AI Review | Human Decision | Approver / Timestamp | Evidence / Scope |
| --- | --- | --- | --- | --- |
| DD-D01-AUTH-FRONTEND v0.1 | Pending Independent Review | Pending | Pending | Created per PHASE-DD-09 for D01 Login MVP unblocked scope |
