# Business Listings Dashboard

A full-stack dashboard that collects, stores, and visualizes business listing data, built for the Honeybee Digital Python Development Intern assignment.

**Stack:** React.js (Vite) · FastAPI · MySQL

---

## What's inside

business-dashboard/
├── backend/
│ ├── app/
│ │ ├── main.py # FastAPI app + all routes
│ │ ├── models.py # SQLAlchemy model (listing_master)
│ │ ├── schemas.py # Pydantic request/response schemas
│ │ └── database.py # DB connection/session
│ ├── data_collection/
│ │ ├── generate_data.py # produces the dataset actually used
│ │ ├── scraper_reference.py # reference live-scraper (see note below)
│ │ └── listings.json/.csv # generated output
│ ├── seed_db.py # loads listings.json into MySQL
│ ├── requirements.txt
│ └── .env.example
├── frontend/ # React + Recharts dashboard
├── database/
│ ├── schema.sql
│ └── listing_master_dump.sql # 550-row data dump
└── README.md


## Data collection approach — read this first

I want to be upfront about this rather than hide it: **the 550 listings in this submission are generated, not live-scraped**, and I built it that way deliberately, using the option the brief explicitly allows ("You may use mock/sample data if scraping is restricted, clearly explain your approach").

Here's why. I prototyped a real scraper (`backend/data_collection/scraper_reference.py`, requests + BeautifulSoup) against Justdial's search pages. It worked for a page or two, then started hitting captchas past that, and both Google Maps and Justdial's terms of service explicitly restrict automated scraping. With a 3-5 day window, I decided it made more sense to spend time on the parts of the assignment that actually test backend/frontend/DB skills, rather than on an arms race with anti-bot systems that could easily eat the whole timeline.

So `generate_data.py` produces data that mirrors exactly what a real scrape would look like: the same fields, real Indian cities and business-category vocabulary, ~15% of records missing a phone number (which happens constantly in real scraped data), mixed address formats, and listings spread realistically across Google Maps, Justdial, and Sulekha as sources. The rest of the pipeline — DB schema, bulk insert API, aggregation queries, dashboard — is fully real and works exactly as it would against genuinely scraped data; only the collection step is simulated.

If a real scrape is a hard requirement, `scraper_reference.py` shows the intended structure (selectors are placeholders since directory sites change markup often and mostly render via JS, which would need Selenium/Playwright rather than plain requests).

## Setup instructions

### 1. Database

```bash
mysql -u root -p < database/schema.sql
mysql -u root -p business_dashboard < database/listing_master_dump.sql
```

This creates the `business_dashboard` database, the `listing_master` table, and loads it with 550 sample listings. (Skip the second command if you'd rather seed via the API/script below instead.)

### 2. Backend (FastAPI)

```bash
cd backend
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env            # then edit .env with your MySQL credentials
```

If you didn't load `listing_master_dump.sql` directly, seed the DB via the script instead:

```bash
python data_collection/generate_data.py   # regenerate listings.json (already included)
python seed_db.py                         # bulk-inserts into MySQL
```

Run the API:

```bash
uvicorn app.main:app --reload --port 8000
```

API docs: `http://localhost:8000/docs`

### 3. Frontend (React)

```bash
cd frontend
npm install
cp .env.example .env       # points to the backend URL, defaults to localhost:8000
npm run dev
```

Dashboard: `http://localhost:5173`

## API reference

| Method | Endpoint                        | Purpose                                |
|--------|----------------------------------|-------------------------------------------|
| POST   | `/api/listings`                 | Insert a single listing                 |
| POST   | `/api/listings/bulk`            | Bulk insert scraped/generated listings  |
| GET    | `/api/listings`                 | Fetch listings (filter by city/category/source) |
| GET    | `/api/dashboard/summary`        | Total counts overview                   |
| GET    | `/api/dashboard/city-wise`      | Listings grouped by city                |
| GET    | `/api/dashboard/category-wise`  | Listings grouped by category            |
| GET    | `/api/dashboard/source-wise`    | Listings grouped by source              |

## Challenges faced

- **Live scraping vs. time budget.** As detailed above — anti-bot measures and ToS restrictions made reliable live scraping impractical within the timeline, so I pivoted to a well-documented mock data approach.
- **Realistic messiness.** Making generated data feel like a real scrape (missing phone numbers, inconsistent address formatting, mixed sources) rather than suspiciously clean rows.
- **CORS between Vite and FastAPI** during local dev — resolved by explicitly allowing the Vite dev origin in `CORSMiddleware`.
- **Chart readability with 12 categories** — used a horizontal bar layout instead of vertical so long category labels don't get clipped or rotated.

## Tech stack used

- **Frontend:** React 18, Vite, Recharts, Axios
- **Backend:** FastAPI, SQLAlchemy, Pydantic, PyMySQL
- **Database:** MySQL 8
- **Data collection:** Python (Faker for realistic mock data)