"""Repo AI yang sedang naik di GitHub (Search API publik)."""

import datetime
import os

from .base import Client

API = "https://api.github.com/search/repositories"


def fetch(query="topic:ai", days=30, limit=30):
    q = query
    if days:
        since = datetime.date.today() - datetime.timedelta(days=days)
        q += f" created:>{since.isoformat()}"
    headers = {}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    data = Client(delay=2).get_json(API, params={
        "q": q,
        "sort": "stars",
        "order": "desc",
        "per_page": min(limit, 100),
    }, headers=headers)
    return [{
        "full_name": r.get("full_name"),
        "description": r.get("description"),
        "stars": r.get("stargazers_count"),
        "forks": r.get("forks_count"),
        "language": r.get("language"),
        "url": r.get("html_url"),
        "topics": r.get("topics", []),
        "created_at": r.get("created_at"),
        "pushed_at": r.get("pushed_at"),
    } for r in data.get("items", [])]
