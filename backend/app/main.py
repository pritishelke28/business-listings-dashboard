from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List, Optional

from . import models, schemas
from .database import engine, get_db, Base

# Create tables if they don't already exist
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Business Listings Dashboard API",
    description="APIs to insert and aggregate scraped business listing data",
    version="1.0.0",
)

# Allow the React dev server to call this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {"message": "Business Listings Dashboard API is running"}


# ---------- Part 3: Insert Listings ----------

@app.post("/api/listings", response_model=schemas.ListingOut, status_code=201)
def create_listing(listing: schemas.ListingCreate, db: Session = Depends(get_db)):
    db_listing = models.ListingMaster(**listing.model_dump())
    db.add(db_listing)
    db.commit()
    db.refresh(db_listing)
    return db_listing


@app.post("/api/listings/bulk", status_code=201)
def bulk_create_listings(payload: schemas.BulkListingCreate, db: Session = Depends(get_db)):
    if not payload.listings:
        raise HTTPException(status_code=400, detail="No listings provided")

    objects = [models.ListingMaster(**item.model_dump()) for item in payload.listings]
    db.bulk_save_objects(objects)
    db.commit()
    return {"inserted": len(objects)}


@app.get("/api/listings", response_model=List[schemas.ListingOut])
def get_listings(
    city: Optional[str] = None,
    category: Optional[str] = None,
    source: Optional[str] = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
):
    query = db.query(models.ListingMaster)
    if city:
        query = query.filter(models.ListingMaster.city == city)
    if category:
        query = query.filter(models.ListingMaster.category == category)
    if source:
        query = query.filter(models.ListingMaster.source == source)
    return query.offset(skip).limit(limit).all()


# ---------- Part 4: Dashboard Aggregation APIs ----------

@app.get("/api/dashboard/summary", response_model=schemas.DashboardSummary)
def dashboard_summary(db: Session = Depends(get_db)):
    total = db.query(func.count(models.ListingMaster.id)).scalar()
    cities = db.query(func.count(func.distinct(models.ListingMaster.city))).scalar()
    categories = db.query(func.count(func.distinct(models.ListingMaster.category))).scalar()
    sources = db.query(func.count(func.distinct(models.ListingMaster.source))).scalar()
    return schemas.DashboardSummary(
        total_listings=total or 0,
        total_cities=cities or 0,
        total_categories=categories or 0,
        total_sources=sources or 0,
    )


@app.get("/api/dashboard/city-wise", response_model=List[schemas.CountItem])
def city_wise_counts(db: Session = Depends(get_db)):
    rows = (
        db.query(models.ListingMaster.city, func.count(models.ListingMaster.id))
        .group_by(models.ListingMaster.city)
        .order_by(func.count(models.ListingMaster.id).desc())
        .all()
    )
    return [schemas.CountItem(label=r[0], count=r[1]) for r in rows]


@app.get("/api/dashboard/category-wise", response_model=List[schemas.CountItem])
def category_wise_counts(db: Session = Depends(get_db)):
    rows = (
        db.query(models.ListingMaster.category, func.count(models.ListingMaster.id))
        .group_by(models.ListingMaster.category)
        .order_by(func.count(models.ListingMaster.id).desc())
        .all()
    )
    return [schemas.CountItem(label=r[0], count=r[1]) for r in rows]


@app.get("/api/dashboard/source-wise", response_model=List[schemas.CountItem])
def source_wise_counts(db: Session = Depends(get_db)):
    rows = (
        db.query(models.ListingMaster.source, func.count(models.ListingMaster.id))
        .group_by(models.ListingMaster.source)
        .order_by(func.count(models.ListingMaster.id).desc())
        .all()
    )
    return [schemas.CountItem(label=r[0], count=r[1]) for r in rows]
