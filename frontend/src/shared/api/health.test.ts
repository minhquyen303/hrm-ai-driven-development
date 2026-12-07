import { describe, expect, it, vi } from 'vitest'
import { getJson } from './client'
import { checkBackend } from './health'

describe('health API contract', () => {
  it('accepts only a healthy response through the relative API URL', async () => {
    const fetchMock = vi.fn().mockResolvedValue(new Response(JSON.stringify({ status: 'UP' })))
    vi.stubGlobal('fetch', fetchMock)
    await expect(checkBackend()).resolves.toBeUndefined()
    expect(fetchMock).toHaveBeenCalledWith('/api/health', expect.objectContaining({ method: 'GET' }))
    vi.unstubAllGlobals()
    vi.useRealTimers()
  })
  it.each([{ status: 'DOWN' }, {}, null, 'UP'] )('rejects an invalid payload: %j', async payload => {
    vi.stubGlobal('fetch', vi.fn().mockResolvedValue(new Response(JSON.stringify(payload))))
    await expect(checkBackend()).rejects.toThrow('Backend is not ready')
    vi.unstubAllGlobals()
    vi.useRealTimers()
  })
  it('rejects non-success HTTP responses', async () => {
    vi.stubGlobal('fetch', vi.fn().mockResolvedValue(new Response('{}', { status: 503 })))
    await expect(checkBackend()).rejects.toThrow('503')
    vi.unstubAllGlobals()
    vi.useRealTimers()
  })
  it('rejects malformed JSON', async () => {
    vi.stubGlobal('fetch', vi.fn().mockResolvedValue(new Response('not-json')))
    await expect(checkBackend()).rejects.toThrow()
    vi.unstubAllGlobals()
    vi.useRealTimers()
  })
  it('aborts a request that exceeds the timeout', async () => {
    vi.useFakeTimers()
    vi.stubGlobal('fetch', vi.fn((_url: string, options: RequestInit) => new Promise((_resolve, reject) => {
      options.signal?.addEventListener('abort', () => reject(new DOMException('Aborted', 'AbortError')))
    })))
    const pending = getJson('/api/health', undefined, 25)
    const assertion = expect(pending).rejects.toThrow('Aborted')
    await vi.advanceTimersByTimeAsync(25)
    await assertion
    vi.unstubAllGlobals()
    vi.useRealTimers()
  })
})
