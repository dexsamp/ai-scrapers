"""Diskusi AI terbaru dari Hacker News (Algolia API publik)."""

from .base import Client

API = "https://hn.algolia.com/api/v1/search_by_date"


def fetch(query="AI", limit=30):
    data = Client().get_json(API, params={
        "query": query,
        "tags": "story",
        "hitsPerPage": limit,
    })
    return [{
        "id": h.get("objectID"),
        "title": h.get("title"),
        "url": h.get("url"),
        "author": h.get("author"),
        "points": h.get("points"),
        "comments": h.get("num_comments"),
        "created_at": h.get("created_at"),
    } for h in data.get("hits", [])]
