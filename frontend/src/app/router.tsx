import { createBrowserRouter } from 'react-router-dom'
import { HomePage } from '../pages/HomePage'

export const router = createBrowserRouter([
  { path: '/', element: <HomePage /> },
  { path: '*', element: <main className="shell"><h1>Page not found</h1><a href="/">Back to HRM</a></main> },
])
