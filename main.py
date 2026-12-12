"""Scrape the Books to Scrape practice catalogue and export clean CSV and JSON files.

Usage:
    python main.py                # scrape all 50 pages into data/
    python main.py --pages 3      # scrape only the first 3 pages
"""

import argparse
import time
from pathlib import Path

import pandas as pd
import requests
from bs4 import BeautifulSoup

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"
RATINGS = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
DATA_DIR = Path(__file__).parent / "data"


def parse_page(html):
    """Extract title, price, availability and rating for each book on one page."""
    soup = BeautifulSoup(html, "html.parser")
    books = []
    for book in soup.find_all("article", class_="product_pod"):
        books.append(
            {
                "Title": book.h3.a["title"],
                "Price": book.find("p", class_="price_color").text,
                "Availability": book.find("p", class_="instock availability").text.strip(),
                "Rating": book.find("p", class_="star-rating")["class"][1],
            }
        )
    return books


def clean(df):
    """Convert prices to numbers and star ratings to 1-5."""
    df = df.copy()
    df["Price"] = df["Price"].str.replace(r"[^0-9.]", "", regex=True).astype(float)
    df["Rating"] = df["Rating"].map(RATINGS)
    return df


def scrape(pages=50, delay=0.5):
    """Download the listing pages politely (one request at a time, with a pause)."""
    session = requests.Session()
    session.headers["User-Agent"] = "books-to-scrape-portfolio-project"
    records = []
    for page in range(1, pages + 1):
        response = session.get(BASE_URL.format(page), timeout=20)
        response.raise_for_status()
        records.extend(parse_page(response.content))
        print(f"Page {page}/{pages}: {len(records)} books so far")
        time.sleep(delay)
    return pd.DataFrame(records)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--pages", type=int, default=50, help="number of listing pages (max 50)")
    args = parser.parse_args()

    DATA_DIR.mkdir(exist_ok=True)
    raw = scrape(min(args.pages, 50))
    raw.to_csv(DATA_DIR / "books.csv", index=False)
    raw.to_json(DATA_DIR / "books.json", orient="records", indent=4)
    clean(raw).to_csv(DATA_DIR / "cleaned_books.csv", index=False)
    print(f"Saved {len(raw)} books to {DATA_DIR}")


if __name__ == "__main__":
    main()
