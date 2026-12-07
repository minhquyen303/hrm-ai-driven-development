import { getJson } from './client'

export async function checkBackend(signal?: AbortSignal): Promise<void> {
  const payload = await getJson('/api/health', signal)
  if (typeof payload !== 'object' || payload === null || !('status' in payload) || payload.status !== 'UP') {
    throw new Error('Backend is not ready')
  }
}
