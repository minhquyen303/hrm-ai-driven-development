import { act, fireEvent, render, screen, within } from '@testing-library/react'
import { describe, expect, it, vi } from 'vitest'
import { HomePage } from './HomePage'

describe('HomePage', () => {
  it('shows Connected after the health API succeeds', async () => {
    vi.stubGlobal('fetch', vi.fn().mockResolvedValue(new Response('{"status":"UP"}')))
    render(<HomePage />)
    expect(screen.getByRole('heading', { level: 1 })).toBeInTheDocument()
    expect(await screen.findByText('Backend Connected')).toBeInTheDocument()
    vi.unstubAllGlobals()
  })

  it('shows Unavailable on network failure and can retry successfully', async () => {
    const fetchMock = vi.fn().mockRejectedValueOnce(new TypeError('Network unavailable'))
      .mockResolvedValueOnce(new Response('{"status":"UP"}'))
    vi.stubGlobal('fetch', fetchMock)
    render(<HomePage />)
    const unavailableText = await screen.findByText('Backend Unavailable')
    const card = unavailableText.closest('section') as HTMLElement
    await act(async () => {
      fireEvent.click(within(card).getByRole('button', { name: 'Check again' }))
    })
    // Use within(card) to scope to the specific card (avoids StrictMode double-render duplicates)
    expect(await within(card).findByText('Backend Connected')).toBeInTheDocument()
    vi.unstubAllGlobals()
  })

  // TC-CI-05: Intentional test failure for CI validation
  it('fails intentionally for CI validation', () => {
    expect(true).toBe(false)
  })
})
