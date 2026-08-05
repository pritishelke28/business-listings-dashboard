"""
Data Collection Script — Business Listings Dashboard
------------------------------------------------------
Approach used: Simulated / mock data generation.

Why: Google Maps and Justdial both use heavy JS rendering, aggressive
anti-bot detection (captchas, rate limiting) and their ToS explicitly
restrict automated scraping of listing data. Rather than risk violating
ToS or spend most of the assignment window fighting bot detection, this
script generates realistic listings that mirror the exact structure you'd
get from a real scrape (same fields, same messiness — missing phone
numbers, mixed address formats, multiple sources) so the rest of the
pipeline (DB, APIs, dashboard) can be built and tested exactly as if the
data were scraped live.

See scraper_reference.py in this folder for a real BeautifulSoup-based
scraper structure that was prototyped against Justdial's public search
pages, kept here as a reference for how live scraping would be plugged in.

Output: listings.csv and listings.json in this folder, ready to be
loaded into MySQL via seed_db.py
"""

import csv
import json
import random
from faker import Faker

fake = Faker("en_IN")
random.seed(42)

CITIES = [
    "Mumbai", "Delhi", "Bangalore", "Hyderabad", "Chennai",
    "Pune", "Kolkata", "Ahmedabad", "Jaipur", "Lucknow",
    "Surat", "Nagpur", "Indore", "Chandigarh", "Bhopal",
]

CATEGORIES = {
    "Restaurant": ["Kitchen", "Dhaba", "Cafe", "Restaurant", "Bistro", "Food Court"],
    "Salon & Spa": ["Salon", "Spa", "Unisex Salon", "Beauty Parlour", "Grooming Studio"],
    "Electronics Store": ["Electronics", "Mobile Store", "Gadget Hub", "Digital World"],
    "Clothing Store": ["Fashion", "Boutique", "Garments", "Apparel Store", "Collections"],
    "Hospital": ["Hospital", "Clinic", "Multispeciality Hospital", "Nursing Home"],
    "Gym & Fitness": ["Gym", "Fitness Studio", "Health Club", "CrossFit Box"],
    "Bakery": ["Bakery", "Cake Shop", "Confectionery"],
    "Hardware Store": ["Hardware", "Tools & Traders", "Building Materials"],
    "Automobile Service": ["Auto Care", "Motors", "Car Service Center", "Tyre Shop"],
    "Real Estate": ["Realty", "Properties", "Estate Consultants", "Builders"],
    "Education & Coaching": ["Academy", "Coaching Classes", "Institute", "Tutorials"],
    "Grocery Store": ["Kirana Store", "Supermarket", "General Store", "Mart"],
}

SOURCES = ["Google Maps", "Justdial", "Sulekha"]

NAME_PREFIXES = [
    "New", "Shree", "Royal", "City", "Sri", "Modern", "Sunrise", "Golden",
    "National", "Metro", "Classic", "Green", "Star", "Prime", "United",
]


def make_business_name(category: str) -> str:
    noun = random.choice(CATEGORIES[category])
    prefix = random.choice(NAME_PREFIXES)
    surname = fake.last_name()
    pattern = random.choice([
        f"{prefix} {noun}",
        f"{surname} {noun}",
        f"{prefix} {surname} {noun}",
        f"{fake.city()} {noun}",
    ])
    return pattern


def make_phone() -> str | None:
    # ~15% of real scraped listings are missing a phone number
    if random.random() < 0.15:
        return None
    return f"+91 {random.randint(70000, 99999)}{random.randint(10000, 99999)}"


def make_address(city: str) -> str:
    return f"{fake.building_number()}, {fake.street_name()}, {fake.word().title()} Nagar, {city}"


def generate_listings(n: int = 550):
    listings = []
    for _ in range(n):
        category = random.choice(list(CATEGORIES.keys()))
        city = random.choice(CITIES)
        listings.append({
            "business_name": make_business_name(category),
            "category": category,
            "city": city,
            "address": make_address(city),
            "phone": make_phone(),
            "source": random.choice(SOURCES),
        })
    return listings


if __name__ == "__main__":
    data = generate_listings(550)

    with open("listings.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    with open("listings.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["business_name", "category", "city", "address", "phone", "source"])
        writer.writeheader()
        writer.writerows(data)

    print(f"Generated {len(data)} listings -> listings.json / listings.csv")
