"""
Loads listings.json (produced by data_collection/generate_data.py) into
the listing_master table in MySQL.

Usage:
    python seed_db.py
"""

import json
import os
from app.database import SessionLocal, engine, Base
from app.models import ListingMaster

DATA_FILE = os.path.join(os.path.dirname(__file__), "data_collection", "listings.json")


def main():
    Base.metadata.create_all(bind=engine)

    if not os.path.exists(DATA_FILE):
        print("listings.json not found. Run: python data_collection/generate_data.py first")
        return

    with open(DATA_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    db = SessionLocal()
    try:
        existing = db.query(ListingMaster).count()
        if existing > 0:
            print(f"Table already has {existing} rows. Skipping insert to avoid duplicates.")
            print("Delete existing rows first if you want to re-seed.")
            return

        objects = [ListingMaster(**item) for item in data]
        db.bulk_save_objects(objects)
        db.commit()
        print(f"Inserted {len(objects)} listings into listing_master.")
    finally:
        db.close()


if __name__ == "__main__":
    main()
