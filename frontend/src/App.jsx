import { useEffect, useState } from 'react'
import { getSummary, getCityWise, getCategoryWise, getSourceWise } from './api'
import CountBarChart from './components/CountBarChart'
import CountPieChart from './components/CountPieChart'

export default function App() {
  const [summary, setSummary] = useState(null)
  const [cityData, setCityData] = useState([])
  const [categoryData, setCategoryData] = useState([])
  const [sourceData, setSourceData] = useState([])
  const [status, setStatus] = useState('loading') // loading | live | error

  useEffect(() => {
    async function load() {
      try {
        const [s, c, cat, src] = await Promise.all([
          getSummary(),
          getCityWise(),
          getCategoryWise(),
          getSourceWise(),
        ])
        setSummary(s)
        setCityData(c)
        setCategoryData(cat)
        setSourceData(src)
        setStatus('live')
      } catch (err) {
        console.error(err)
        setStatus('error')
      }
    }
    load()
  }, [])

  return (
    <div className="app">
      <header className="masthead">
        <div>
          <p className="masthead-eyebrow">Directory Intelligence</p>
          <h1>Business Listings Dashboard</h1>
        </div>
        <div className="masthead-meta">
          <div>
            <span className={`status-dot ${status === 'live' ? 'live' : status === 'error' ? 'down' : ''}`} />
            {status === 'live' ? 'API connected' : status === 'error' ? 'API unreachable' : 'connecting…'}
          </div>
          <div>listing_master · MySQL</div>
        </div>
      </header>

      {status === 'error' && (
        <div className="state-msg error">
          Could not reach the FastAPI backend at the configured URL. Make sure it's running
          (uvicorn app.main:app --reload) and the database has been seeded.
        </div>
      )}

      {summary && (
        <section className="summary-row">
          <div className="summary-card">
            <p className="summary-label">Total listings</p>
            <p className="summary-value accent">{summary.total_listings}</p>
          </div>
          <div className="summary-card">
            <p className="summary-label">Cities covered</p>
            <p className="summary-value">{summary.total_cities}</p>
          </div>
          <div className="summary-card">
            <p className="summary-label">Categories</p>
            <p className="summary-value">{summary.total_categories}</p>
          </div>
          <div className="summary-card">
            <p className="summary-label">Sources</p>
            <p className="summary-value">{summary.total_sources}</p>
          </div>
        </section>
      )}

      <div className="panel-grid">
        <div className="panel">
          <div className="panel-header">
            <h2>City-wise distribution</h2>
            <span className="panel-tag">top {Math.min(cityData.length, 15)}</span>
          </div>
          {cityData.length > 0 ? (
            <CountBarChart data={cityData.slice(0, 15)} color="#e8a04c" height={340} />
          ) : (
            <p className="state-msg">{status === 'loading' ? 'Loading…' : 'No data yet'}</p>
          )}
        </div>

        <div className="panel">
          <div className="panel-header">
            <h2>Source-wise share</h2>
            <span className="panel-tag">by platform</span>
          </div>
          {sourceData.length > 0 ? (
            <CountPieChart data={sourceData} height={340} />
          ) : (
            <p className="state-msg">{status === 'loading' ? 'Loading…' : 'No data yet'}</p>
          )}
        </div>

        <div className="panel wide">
          <div className="panel-header">
            <h2>Category-wise distribution</h2>
            <span className="panel-tag">{categoryData.length} categories</span>
          </div>
          {categoryData.length > 0 ? (
            <CountBarChart data={categoryData} color="#5fb3a3" height={380} />
          ) : (
            <p className="state-msg">{status === 'loading' ? 'Loading…' : 'No data yet'}</p>
          )}
        </div>
      </div>

      <footer className="app-footer">
        <span>Business Listings Dashboard — Honeybee Digital assignment</span>
        <span>React · FastAPI · MySQL</span>
      </footer>
    </div>
  )
}
