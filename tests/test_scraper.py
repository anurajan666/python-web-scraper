"""
Unit Tests for Python Web Scraper
"""

import unittest
from unittest.mock import patch, MagicMock
from bs4 import BeautifulSoup
from src.scraper import QuotesScraper, BooksScraper, CustomScraper, ScrapedItem


MOCK_QUOTES_HTML = """
<html><body>
  <div class="quote">
    <span class="text">\u201cLife is what happens when you\u2019re busy making other plans.\u201d</span>
    <small class="author">John Lennon</small>
    <div class="tags"><a class="tag">life</a><a class="tag">plans</a></div>
  </div>
  <div class="quote">
    <span class="text">\u201cThe world is a book and those who do not travel read only one page.\u201d</span>
    <small class="author">Augustine of Hippo</small>
    <div class="tags"><a class="tag">travel</a></div>
  </div>
</body></html>
"""

MOCK_BOOKS_HTML = """
<html><body>
  <article class="product_pod">
    <h3><a href="#" title="A Light in the Attic">A Light in the Attic</a></h3>
    <p class="price_color">£51.77</p>
    <p class="star-rating Three"></p>
    <p class="availability">In stock</p>
  </article>
</body></html>
"""


class TestQuotesScraper(unittest.TestCase):

    @patch("src.scraper.requests.Session.get")
    def test_scrape_returns_items(self, mock_get):
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.text = MOCK_QUOTES_HTML
        mock_get.return_value = mock_response

        # Second call returns empty page to stop pagination
        empty_html = "<html><body></body></html>"
        mock_response2 = MagicMock()
        mock_response2.status_code = 200
        mock_response2.text = empty_html
        mock_get.side_effect = [mock_response, mock_response2]

        scraper = QuotesScraper(delay=0)
        results = scraper.scrape(max_pages=1)

        self.assertEqual(len(results), 2)
        self.assertEqual(results[0].author, "John Lennon")
        self.assertIn("life", results[0].tags)

    @patch("src.scraper.requests.Session.get")
    def test_scrape_handles_network_error(self, mock_get):
        import requests
        mock_get.side_effect = requests.RequestException("Connection error")
        scraper = QuotesScraper(delay=0)
        results = scraper.scrape(max_pages=1)
        self.assertEqual(results, [])


class TestBooksScraper(unittest.TestCase):

    @patch("src.scraper.requests.Session.get")
    def test_scrape_returns_books(self, mock_get):
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.text = MOCK_BOOKS_HTML
        mock_response2 = MagicMock()
        mock_response2.status_code = 200
        mock_response2.text = "<html><body></body></html>"
        mock_get.side_effect = [mock_response, mock_response2]

        scraper = BooksScraper(delay=0)
        results = scraper.scrape(max_pages=1)

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].title, "A Light in the Attic")
        self.assertEqual(results[0].extra["price"], "£51.77")
        self.assertEqual(results[0].extra["rating"], 3)


class TestScrapedItem(unittest.TestCase):

    def test_default_fields(self):
        item = ScrapedItem(title="Test", content="Content")
        self.assertEqual(item.tags, [])
        self.assertIsNone(item.author)
        self.assertIsNone(item.url)
        self.assertEqual(item.extra, {})


if __name__ == "__main__":
    unittest.main()
