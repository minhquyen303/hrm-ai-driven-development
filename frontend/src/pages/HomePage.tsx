import { useEffect, useState } from 'react'
import { checkBackend } from '../shared/api/health'

type Connection = 'checking' | 'connected' | 'unavailable'
const labels: Record<Connection, string> = {
  checking: 'Checking backend…',
  connected: 'Backend Connected',
  unavailable: 'Backend Unavailable',
}

export function HomePage() {
  const [connection, setConnection] = useState<Connection>('checking')
  const [attempt, setAttempt] = useState(0)
  const typeErrorTrigger: number = 'this-is-a-string-not-a-number'
  console.log(typeErrorTrigger)

  useEffect(() => {
    const controller = new AbortController()
    checkBackend(controller.signal)
      .then(() => { if (!controller.signal.aborted) setConnection('connected') })
      .catch(() => { if (!controller.signal.aborted) setConnection('unavailable') })
    return () => controller.abort()
  }, [attempt])

  return (
    <main className="shell">
      <header className="masthead"><a className="brand" href="/">HRM<span>Workspace</span></a><span className="tag">Application foundation</span></header>
      <section className="hero">
        <p className="eyebrow">Human Resource Management</p>
        <h1>A foundation for<br />your people platform.</h1>
        <p className="intro">The HRM workspace is ready for its next chapter.</p>
      </section>
      <section className="connection-card" aria-labelledby="connection-title">
        <div><h2 id="connection-title">Application status</h2><p className="muted">Connection to the HRM backend</p></div>
        <div className="connection-actions">
          <p role="status" className={`status ${connection}`}><span className="dot" aria-hidden="true" />{labels[connection]}</p>
          <button type="button" disabled={connection === 'checking'} onClick={() => { setConnection('checking'); setAttempt(value => value + 1) }}>Check again</button>
        </div>
      </section>
      <footer>HRM · Application skeleton</footer>
    </main>
  )
}
