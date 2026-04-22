import { useState } from 'react'

function App() {
  const [url, setUrl] = useState('')
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const handleSubmit = async (event) => {
    event.preventDefault()
    setError('')
    setResult(null)
    if (!url.trim()) {
      setError('Enter a URL to scan.')
      return
    }

    setLoading(true)
    try {
      const response = await fetch('http://localhost:5000/predict', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ url }),
      })

      const payload = await response.json()
      if (!response.ok) {
        setError(payload.error || 'Unable to analyze URL.')
      } else {
        setResult(payload)
      }
    } catch (err) {
      setError('Cannot reach the backend. Is Flask running?')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="app-shell">
      <div className="card">
        <h1>Phishing & Malware Detector</h1>
        <p>Paste a website URL and get a safety prediction from the hybrid AI model.</p>

        <form onSubmit={handleSubmit}>
          <input
            type="text"
            placeholder="https://example.com"
            value={url}
            onChange={(e) => setUrl(e.target.value)}
          />
          <button type="submit" disabled={loading}>
            {loading ? 'Scanning...' : 'Scan URL'}
          </button>
        </form>

        {error && <div className="error">{error}</div>}

        {result && (
          <div className="result-card">
            <div className={`badge ${result.prediction.toLowerCase()}`}>
              {result.prediction}
            </div>
            <p>Confidence: {result.confidence}%</p>
            <p>Safe score: {Math.round(result.scores.safe * 100)}%</p>
            <p>Phishing score: {Math.round(result.scores.phishing * 100)}%</p>
          </div>
        )}
      </div>
    </div>
  )
}

export default App
