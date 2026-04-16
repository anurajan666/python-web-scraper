"""
Web Scraper Module
Supports scraping quotes, books, and custom URLs.
"""

import requests
from bs4 import BeautifulSoup
import time
import logging
from typing import Optional
from dataclasses import dataclass, field

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    )
}


@dataclass
class ScrapedItem:
    title: str
    content: str
    tags: list = field(default_factory=list)
    author: Optional[str] = None
    url: Optional[str] = None
    extra: dict = field(default_factory=dict)


class BaseScraper:
    def __init__(self, delay: float = 1.0, timeout: int = 10):
        self.delay = delay
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update(HEADERS)

    def fetch(self, url: str) -> Optional[BeautifulSoup]:
        try:
            logger.info(f"Fetching: {url}")
            response = self.session.get(url, timeout=self.timeout)
            response.raise_for_status()
            time.sleep(self.delay)
            return BeautifulSoup(response.text, "html.parser")
        except requests.RequestException as e:
            logger.error(f"Failed to fetch {url}: {e}")
            return None

    def scrape(self, *args, **kwargs):
        raise NotImplementedError("Subclasses must implement scrape()")


class QuotesScraper(BaseScraper):
    """Scrapes quotes from https://quotes.toscrape.com (a legal practice site)."""

    BASE_URL = "https://quotes.toscrape.com"

    def scrape(self, max_pages: int = 5) -> list[ScrapedItem]:
        results = []
        page = 1

        while page <= max_pages:
            url = f"{self.BASE_URL}/page/{page}/"
            soup = self.fetch(url)

            if not soup:
                break

            quotes = soup.select("div.quote")
            if not quotes:
                logger.info("No more quotes found.")
                break

            for q in quotes:
                text = q.select_one("span.text")
                author = q.select_one("small.author")
                tags = q.select("a.tag")

                results.append(ScrapedItem(
                    title=author.get_text(strip=True) if author else "Unknown",
                    content=text.get_text(strip=True) if text else "",
                    author=author.get_text(strip=True) if author else None,
                    tags=[t.get_text(strip=True) for t in tags],
                    url=url,
                ))

            logger.info(f"Page {page}: scraped {len(quotes)} quotes")
            page += 1

        return results


class BooksScraper(BaseScraper):
    """Scrapes books from https://books.toscrape.com (a legal practice site)."""

    BASE_URL = "https://books.toscrape.com"

    RATING_MAP = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}

    def scrape(self, max_pages: int = 3) -> list[ScrapedItem]:
        results = []
        page = 1

        while page <= max_pages:
            url = f"{self.BASE_URL}/catalogue/page-{page}.html"
            soup = self.fetch(url)

            if not soup:
                break

            books = soup.select("article.product_pod")
            if not books:
                break

            for book in books:
                title_el = book.select_one("h3 > a")
                price_el = book.select_one("p.price_color")
                rating_el = book.select_one("p.star-rating")
                avail_el = book.select_one("p.availability")

                rating_word = rating_el["class"][1] if rating_el else "Zero"
                rating = self.RATING_MAP.get(rating_word, 0)

                results.append(ScrapedItem(
                    title=title_el["title"] if title_el else "Unknown",
                    content=price_el.get_text(strip=True) if price_el else "N/A",
                    tags=["books"],
                    url=url,
                    extra={
                        "price": price_el.get_text(strip=True) if price_el else "N/A",
                        "rating": rating,
                        "availability": avail_el.get_text(strip=True) if avail_el else "N/A",
                    }
                ))

            logger.info(f"Page {page}: scraped {len(books)} books")
            page += 1

        return results


class CustomScraper(BaseScraper):
    """Generic scraper — provide a URL and CSS selectors to extract data."""

    def scrape(
        self,
        url: str,
        item_selector: str,
        title_selector: str = "h1, h2, h3",
        content_selector: str = "p",
    ) -> list[ScrapedItem]:
        soup = self.fetch(url)
        if not soup:
            return []

        results = []
        items = soup.select(item_selector)

        for item in items:
            title_el = item.select_one(title_selector)
            content_el = item.select_one(content_selector)

            results.append(ScrapedItem(
                title=title_el.get_text(strip=True) if title_el else "N/A",
                content=content_el.get_text(strip=True) if content_el else "N/A",
                url=url,
            ))

        logger.info(f"Custom scrape: found {len(results)} items from {url}")
        return results
