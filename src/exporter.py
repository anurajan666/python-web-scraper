"""
Exporter Module
Save scraped data to CSV or JSON.
"""

import csv
import json
import os
from datetime import datetime
from src.scraper import ScrapedItem

OUTPUT_DIR = "output"


def _ensure_output_dir():
    os.makedirs(OUTPUT_DIR, exist_ok=True)


def _timestamp():
    return datetime.now().strftime("%Y%m%d_%H%M%S")


def export_csv(items: list[ScrapedItem], filename: str = None) -> str:
    _ensure_output_dir()
    filename = filename or f"{OUTPUT_DIR}/results_{_timestamp()}.csv"

    fieldnames = ["title", "content", "author", "tags", "url", "extra"]

    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for item in items:
            writer.writerow({
                "title": item.title,
                "content": item.content,
                "author": item.author or "",
                "tags": ", ".join(item.tags),
                "url": item.url or "",
                "extra": json.dumps(item.extra) if item.extra else "",
            })

    print(f"✅ CSV saved: {filename} ({len(items)} records)")
    return filename


def export_json(items: list[ScrapedItem], filename: str = None) -> str:
    _ensure_output_dir()
    filename = filename or f"{OUTPUT_DIR}/results_{_timestamp()}.json"

    data = [
        {
            "title": item.title,
            "content": item.content,
            "author": item.author,
            "tags": item.tags,
            "url": item.url,
            "extra": item.extra,
        }
        for item in items
    ]

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    print(f"✅ JSON saved: {filename} ({len(items)} records)")
    return filename
