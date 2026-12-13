// DD-D01-FE-03: TokenStorage (In-Memory Storage Module)
// Securely stores JWT access token exclusively in memory (no localStorage/sessionStorage)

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