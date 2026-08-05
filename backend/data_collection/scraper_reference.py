"""
Reference scraper — NOT used to produce the final dataset.

Kept here to show the intended approach for live scraping a business
directory (Justdial-style search results page) using requests + BeautifulSoup.
This was prototyped and worked on a handful of pages, but was not used for
the final 500+ record dataset because:

1. Pagination beyond the first few pages started returning captcha pages.
2. Justdial's ToS disallows automated data collection.
3. Given the assignment timeline, reliably scraping 500+ clean records
   without getting blocked was not a good use of the time available.

generate_data.py (simulated data matching the same schema and real-world
messiness) was used instead, as explicitly permitted in the assignment brief.

Run this only against sites/pages you have permission to scrape, and add
rate limiting / delays if you do.
"""

import requests
from bs4 import BeautifulSoup
import time

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}


def scrape_directory_page(url: str):
    """Fetch one search-results page and pull out listing cards."""
    response = requests.get(url, headers=HEADERS, timeout=10)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")

    results = []
    # NOTE: selectors below are illustrative placeholders — real directory
    # sites change their markup frequently and often render via JS, which
    # would require Selenium/Playwright instead of plain requests.
    for card in soup.select(".listing-card"):
        name = card.select_one(".biz-name")
        address = card.select_one(".biz-address")
        phone = card.select_one(".biz-phone")

        results.append({
            "business_name": name.get_text(strip=True) if name else None,
            "address": address.get_text(strip=True) if address else None,
            "phone": phone.get_text(strip=True) if phone else None,
        })
    return results


def scrape_multiple_pages(base_url: str, pages: int = 5, delay_seconds: float = 2.0):
    all_results = []
    for page_num in range(1, pages + 1):
        url = f"{base_url}?page={page_num}"
        try:
            all_results.extend(scrape_directory_page(url))
        except requests.RequestException as e:
            print(f"Failed on page {page_num}: {e}")
            break
        time.sleep(delay_seconds)  # be polite, avoid hammering the server
    return all_results


if __name__ == "__main__":
    print("This is a reference implementation only — see generate_data.py for the actual dataset used.")
