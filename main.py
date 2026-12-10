"""
Project 04: Web Scraper for Headlines & Quotes
Uses requests + BeautifulSoup to collect Hacker News headlines or sample quotes.
"""

import json
from datetime import datetime
from pathlib import Path

import requests
from bs4 import BeautifulSoup

OUTPUT_DIR = Path("output")
HEADLINES_URL = "https://news.ycombinator.com/"
QUOTES_URL = "https://quotes.toscrape.com/"


def fetch_page(url):
    """Download a page and return its HTML, with useful error handling."""
    headers = {"User-Agent": "Mozilla/5.0 (compatible; StudentWebScraper/1.0)"}
    try:
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()
        return response.text
    except requests.exceptions.Timeout:
        print("Request timed out. Please try again.")
    except requests.exceptions.HTTPError as error:
        print(f"Website returned an HTTP error: {error}")
    except requests.exceptions.RequestException as error:
        print(f"Could not connect to website: {error}")
    return None


def scrape_headlines(limit=20):
    """Extract story titles and links from Hacker News."""
    html = fetch_page(HEADLINES_URL)
    if not html:
        return []

    soup = BeautifulSoup(html, "html.parser")
    results = []
    for item in soup.select("span.titleline > a")[:limit]:
        title = item.get_text(strip=True)
        link = item.get("href", "")
        results.append({
            "title": title,
            "url": link,
            "source": "Hacker News",
            "scraped_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        })
    return results


def scrape_quotes(limit=20):
    """Extract quotes, authors and tags from Quotes to Scrape."""
    html = fetch_page(QUOTES_URL)
    if not html:
        return []

    soup = BeautifulSoup(html, "html.parser")
    results = []
    for item in soup.select("div.quote")[:limit]:
        quote = item.select_one("span.text")
        author = item.select_one("small.author")
        tags = [tag.get_text(strip=True) for tag in item.select("div.tags a.tag")]
        if quote and author:
            results.append({
                "quote": quote.get_text(strip=True),
                "author": author.get_text(strip=True),
                "tags": tags,
                "source": "Quotes to Scrape",
                "scraped_at": datetime.now().astimezone().isoformat(timespec="seconds"),
            })
    return results


def save_results(records, filename, file_format):
    """Save scraped records as readable TXT or structured JSON."""
    OUTPUT_DIR.mkdir(exist_ok=True)
    path = OUTPUT_DIR / filename

    if file_format == "json":
        path.write_text(json.dumps(records, indent=4, ensure_ascii=False), encoding="utf-8")
    else:
        with path.open("w", encoding="utf-8") as file:
            for index, record in enumerate(records, start=1):
                file.write(f"{index}. ")
                if "title" in record:
                    file.write(f"{record['title']}\n   URL: {record['url']}\n")
                else:
                    file.write(f"{record['quote']}\n   Author: {record['author']}\n")
                    if record["tags"]:
                        file.write(f"   Tags: {', '.join(record['tags'])}\n")
                file.write("\n")
    return path


def main():
    print("\n=== Web Scraper: Headlines & Quotes ===")
    print("1. Scrape tech headlines (Hacker News)")
    print("2. Scrape quotes (Quotes to Scrape)")
    print("3. Exit")

    while True:
        choice = input("\nChoose an option (1-3): ").strip()
        if choice == "3":
            print("Goodbye!")
            break
        if choice not in ("1", "2"):
            print("Please enter 1, 2, or 3.")
            continue

        raw_limit = input("How many items? (1-50, default 20): ").strip()
        try:
            limit = 20 if not raw_limit else int(raw_limit)
            if not 1 <= limit <= 50:
                raise ValueError
        except ValueError:
            print("Enter a whole number from 1 to 50.")
            continue

        records = scrape_headlines(limit) if choice == "1" else scrape_quotes(limit)
        if not records:
            print("No data was collected. Check your internet connection and try again.")
            continue

        print(f"\nCollected {len(records)} records.")
        print("Save format: 1. TXT  2. JSON")
        fmt_choice = input("Choose format (1-2): ").strip()
        if fmt_choice not in ("1", "2"):
            print("Invalid format. Saving as JSON.")
            fmt_choice = "2"

        kind = "headlines" if choice == "1" else "quotes"
        extension = "txt" if fmt_choice == "1" else "json"
        output_path = save_results(records, f"{kind}.{extension}", extension)
        print(f"Saved successfully: {output_path}")


if __name__ == "__main__":
    main()
