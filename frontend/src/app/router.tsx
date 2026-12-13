import { createBrowserRouter, Navigate, Outlet, useLocation } from 'react-router-dom'
import { HomePage } from '../pages/HomePage'
import { LoginPage } from '../modules/authentication/components/LoginPage'
import { AuthProvider, useAuth } from '../modules/authentication/context/AuthContext'

function RequireAuth() {
  const { isAuthenticated, loading } = useAuth();
  const location = useLocation();

  if (loading) {
    return <main className="shell" style={{display: 'flex', justifyContent: 'center', paddingTop: '100px'}}>Loading...</main>;
  }

  return isAuthenticated ? <Outlet /> : <Navigate to="/login" replace state={{ from: location }} />;
}

export const router = createBrowserRouter([
  {
    element: <AuthProvider><Outlet /></AuthProvider>,
    children: [
      { path: '/login', element: <LoginPage /> },
      {
        element: <RequireAuth />,
        children: [
          { path: '/', element: <HomePage /> },
          { path: '/dashboard', element: <main className="shell"><h1>Dashboard</h1></main> },
        ]
      },
    ]
  },
  { path: '*', element: <Navigate to="/" replace /> },
])
