"""Paper terbaru dari arXiv (API publik resmi)."""

import xml.etree.ElementTree as ET

from .base import Client

ATOM = "{http://www.w3.org/2005/Atom}"
API = "http://export.arxiv.org/api/query"


def fetch(query="cat:cs.AI", limit=25, sort="submittedDate"):
    params = {
        "search_query": query,
        "start": 0,
        "max_results": limit,
        "sortBy": sort,
        "sortOrder": "descending",
    }
    root = ET.fromstring(Client(delay=3).get(API, params=params).text)
    rows = []
    for entry in root.findall(ATOM + "entry"):
        rows.append({
            "id": (entry.findtext(ATOM + "id") or "").strip(),
            "title": " ".join((entry.findtext(ATOM + "title") or "").split()),
            "summary": " ".join((entry.findtext(ATOM + "summary") or "").split()),
            "authors": [a.findtext(ATOM + "name") for a in entry.findall(ATOM + "author")],
            "published": entry.findtext(ATOM + "published"),
            "updated": entry.findtext(ATOM + "updated"),
            "categories": [c.get("term") for c in entry.findall(ATOM + "category")],
            "pdf": next((l.get("href") for l in entry.findall(ATOM + "link") if l.get("title") == "pdf"), ""),
        })
    return rows
