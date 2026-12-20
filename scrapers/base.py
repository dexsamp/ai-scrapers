"""Shared HTTP client and output helpers for the scrapers."""

import csv
import json
import os
import time

import requests

USER_AGENT = "ai-scrapers/1.0 (+https://github.com/dexsamp/ai-scrapers)"
DEFAULT_DELAY = 1.0


class Client:
    """Small polite HTTP client: one request at a time, fixed delay between calls."""

    def __init__(self, delay=DEFAULT_DELAY):
        self.session = requests.Session()
        self.session.headers["User-Agent"] = USER_AGENT
        self.delay = delay
        self._last = 0.0

    def get(self, url, **kwargs):
        wait = self.delay - (time.time() - self._last)
        if wait > 0:
            time.sleep(wait)
        response = self.session.get(url, timeout=30, **kwargs)
        self._last = time.time()
        response.raise_for_status()
        return response

    def get_json(self, url, **kwargs):
        return self.get(url, **kwargs).json()


def save(rows, out_path):
    """Write rows as JSONL and a matching CSV next to it."""
    if not rows:
        print("Tidak ada data.")
        return out_path
    os.makedirs(os.path.dirname(os.path.abspath(out_path)) or ".", exist_ok=True)
    jsonl_path = out_path if out_path.endswith(".jsonl") else out_path + ".jsonl"
    with open(jsonl_path, "w", encoding="utf-8") as fh:
        for row in rows:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")
    csv_path = jsonl_path[:-6] + ".csv"
    keys = list(dict.fromkeys(key for row in rows for key in row))
    with open(csv_path, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=keys)
        writer.writeheader()
        for row in rows:
            writer.writerow({key: row.get(key, "") for key in keys})
    print(f"{len(rows)} baris -> {jsonl_path} + {csv_path}")
    return jsonl_path
