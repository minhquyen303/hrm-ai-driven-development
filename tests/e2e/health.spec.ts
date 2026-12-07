import { test, expect } from '../../frontend/node_modules/@playwright/test'

test('real browser connects to the backend through the frontend proxy', async ({ page, request }) => {
  const response = await request.get('/api/health')
  expect(response.status()).toBe(200)
  expect(await response.json()).toEqual({ status: 'UP' })
  await page.goto('/')
  await expect(page.getByText('Backend Connected')).toBeVisible()
  const forbidden = await request.get('/api/employees')
  expect(forbidden.status()).toBe(403)
})

test('browser reports Unavailable when its health request cannot reach the backend', async ({ page }) => {
  await page.route('**/api/health', route => route.abort('connectionrefused'))
  await page.goto('/')
  await expect(page.getByText('Backend Unavailable')).toBeVisible()
})
