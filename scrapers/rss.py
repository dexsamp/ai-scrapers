"""Berita AI dari feed RSS/Atom publik."""

import xml.etree.ElementTree as ET

from .base import Client

FEEDS = {
    "techcrunch-ai": "https://techcrunch.com/category/artificial-intelligence/feed/",
    "verge-ai": "https://www.theverge.com/rss/ai-artificial-intelligence/index.xml",
    "mit-ai": "https://news.mit.edu/rss/topic/artificial-intelligence2",
}
ATOM = "{http://www.w3.org/2005/Atom}"


def fetch(feed="techcrunch-ai", url=None, limit=25):
    url = url or FEEDS[feed]
    root = ET.fromstring(Client().get(url).text)
    rows = []
    for node in root.iter():
        if node.tag not in ("item", ATOM + "entry"):
            continue
        rows.append({
            "source": feed,
            "title": _text(node, "title"),
            "link": _link(node),
            "published": _text(node, "pubDate") or _text(node, ATOM + "published") or _text(node, ATOM + "updated"),
            "summary": _text(node, "description") or _text(node, ATOM + "summary"),
        })
        if len(rows) >= limit:
            break
    return rows


def _text(node, tag):
    element = node.find(tag)
    return (element.text or "").strip() if element is not None and element.text else ""


def _link(node):
    element = node.find("link")
    if element is None:
        return ""
    return (element.text or element.get("href") or "").strip()
