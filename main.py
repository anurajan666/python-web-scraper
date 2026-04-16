"""
Python Web Scraper — CLI Entry Point

Usage:
    python main.py --mode quotes
    python main.py --mode books --pages 2 --format json
    python main.py --mode custom --url https://example.com --selector "div.item"
"""

import argparse
import sys
from src.scraper import QuotesScraper, BooksScraper, CustomScraper
from src.exporter import export_csv, export_json


def parse_args():
    parser = argparse.ArgumentParser(
        description="🕷️  Python Web Scraper — scrape quotes, books, or any custom URL",
        formatter_class=argparse.RawTextHelpFormatter,
    )

    parser.add_argument(
        "--mode",
        choices=["quotes", "books", "custom"],
        default="quotes",
        help="Scraping mode:\n  quotes — scrape quotes.toscrape.com\n  books  — scrape books.toscrape.com\n  custom — scrape a custom URL",
    )
    parser.add_argument("--pages", type=int, default=3, help="Number of pages to scrape (default: 3)")
    parser.add_argument("--format", choices=["csv", "json", "both"], default="both", help="Output format (default: both)")
    parser.add_argument("--delay", type=float, default=1.0, help="Delay between requests in seconds (default: 1.0)")
    parser.add_argument("--url", type=str, help="[custom mode] Target URL to scrape")
    parser.add_argument("--selector", type=str, default="div", help="[custom mode] CSS selector for items")
    parser.add_argument("--title-selector", type=str, default="h2", help="[custom mode] CSS selector for title")
    parser.add_argument("--content-selector", type=str, default="p", help="[custom mode] CSS selector for content")

    return parser.parse_args()


def main():
    args = parse_args()

    print("\n" + "=" * 50)
    print("🕷️   Python Web Scraper")
    print("=" * 50)
    print(f"  Mode    : {args.mode}")
    print(f"  Pages   : {args.pages}")
    print(f"  Format  : {args.format}")
    print(f"  Delay   : {args.delay}s")
    print("=" * 50 + "\n")

    results = []

    if args.mode == "quotes":
        scraper = QuotesScraper(delay=args.delay)
        results = scraper.scrape(max_pages=args.pages)

    elif args.mode == "books":
        scraper = BooksScraper(delay=args.delay)
        results = scraper.scrape(max_pages=args.pages)

    elif args.mode == "custom":
        if not args.url:
            print("❌ --url is required for custom mode.")
            sys.exit(1)
        scraper = CustomScraper(delay=args.delay)
        results = scraper.scrape(
            url=args.url,
            item_selector=args.selector,
            title_selector=args.title_selector,
            content_selector=args.content_selector,
        )

    if not results:
        print("⚠️  No results found. Check the URL or selectors.")
        sys.exit(0)

    print(f"\n✅ Total items scraped: {len(results)}\n")

    if args.format in ("csv", "both"):
        export_csv(results)
    if args.format in ("json", "both"):
        export_json(results)

    print("\n🎉 Done! Check the /output folder for your files.\n")


if __name__ == "__main__":
    main()
