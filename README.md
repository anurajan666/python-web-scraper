# 🕷️ Python Web Scraper

A clean, modular, and extensible web scraping application built with Python, `requests`, and `BeautifulSoup4`. Supports multiple scraping modes and exports data to **CSV** and/or **JSON**.

---

## 📸 Features

- ✅ Scrape **quotes** from [quotes.toscrape.com](https://quotes.toscrape.com)
- ✅ Scrape **books** (title, price, rating) from [books.toscrape.com](https://books.toscrape.com)
- ✅ **Custom mode** — scrape any website using CSS selectors
- ✅ Export results to **CSV** and/or **JSON**
- ✅ Configurable request delay (respectful scraping)
- ✅ Clean project structure with unit tests
- ✅ CLI interface with `argparse`

---

## 📁 Project Structure

```
python-web-scraper/
│
├── src/
│   ├── __init__.py         # Package exports
│   ├── scraper.py          # Scraper classes (Quotes, Books, Custom)
│   └── exporter.py         # CSV & JSON export utilities
│
├── tests/
│   └── test_scraper.py     # Unit tests (unittest + mocking)
│
├── output/                 # Scraped data saved here (auto-created)
│
├── main.py                 # CLI entry point
├── requirements.txt        # Python dependencies
├── .gitignore
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/python-web-scraper.git
cd python-web-scraper
```

### 2. Create a Virtual Environment (recommended)

```bash
python -m venv venv

# Activate on Windows
venv\Scripts\activate

# Activate on macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🚀 Usage

### Scrape Quotes (default)

```bash
python main.py --mode quotes --pages 3 --format both
```

### Scrape Books

```bash
python main.py --mode books --pages 2 --format csv
```

### Custom URL Scraping

```bash
python main.py --mode custom \
  --url https://example.com \
  --selector "div.post" \
  --title-selector "h2" \
  --content-selector "p"
```

---

## 🔧 CLI Arguments

| Argument           | Description                                         | Default   |
|--------------------|-----------------------------------------------------|-----------|
| `--mode`           | `quotes`, `books`, or `custom`                      | `quotes`  |
| `--pages`          | Number of pages to scrape                           | `3`       |
| `--format`         | Output format: `csv`, `json`, or `both`             | `both`    |
| `--delay`          | Delay (seconds) between requests                    | `1.0`     |
| `--url`            | Target URL *(custom mode only)*                     | —         |
| `--selector`       | CSS selector for items *(custom mode only)*         | `div`     |
| `--title-selector` | CSS selector for title within each item             | `h2`      |
| `--content-selector` | CSS selector for content within each item         | `p`       |

---

## 📤 Output

Results are saved inside the `/output` folder:

```
output/
├── results_20240416_143022.csv
└── results_20240416_143022.json
```

**Sample JSON output:**

```json
[
  {
    "title": "Albert Einstein",
    "content": "\u201cThe world as we have created it is a process of our thinking.\u201d",
    "author": "Albert Einstein",
    "tags": ["change", "deep-thoughts", "thinking"],
    "url": "https://quotes.toscrape.com/page/1/",
    "extra": {}
  }
]
```

---

## 🧪 Running Tests

```bash
python -m pytest tests/ -v
```

Or with the built-in `unittest`:

```bash
python -m unittest discover tests/
```

---

## 🛠️ Tech Stack

| Tool             | Purpose                        |
|------------------|-------------------------------|
| `requests`       | HTTP requests                  |
| `beautifulsoup4` | HTML parsing                   |
| `lxml`           | Fast HTML parser backend       |
| `unittest`       | Testing framework              |
| `argparse`       | CLI argument parsing           |

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a new branch (`git checkout -b feature/my-feature`)
3. Commit your changes (`git commit -m 'Add my feature'`)
4. Push to the branch (`git push origin feature/my-feature`)
5. Open a Pull Request

---

## ⚠️ Disclaimer

This scraper is built for **educational purposes** and uses legally designated practice websites. Always check a website's `robots.txt` and Terms of Service before scraping. Never scrape at a rate that could harm a server.

---

## 📄 License

MIT License — free to use, modify, and distribute.

---

## 👤 Author

Anurajan
[GitHub](https://github.com/anurajan666) · [LinkedIn](https://linkedin.com/in/anurajanmariyathas)  · [Upwork]([https://www.upwork.com/freelancers/~018650b61246007c00]

> 💼 Available for Python freelance work — web scraping, automation, data pipelines.
"# python-web-scraper" 
