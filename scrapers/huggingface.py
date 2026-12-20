"""Model dan statistik dari Hugging Face Hub (API publik)."""

from .base import Client

API = "https://huggingface.co/api/models"


def fetch(search="", limit=30, sort="downloads"):
    models = Client().get_json(API, params={
        "search": search,
        "limit": limit,
        "sort": sort,
        "direction": -1,
    })
    return [{
        "id": m.get("id"),
        "author": (m.get("id") or "").split("/")[0],
        "downloads": m.get("downloads", 0),
        "likes": m.get("likes", 0),
        "pipeline": m.get("pipeline_tag"),
        "tags": m.get("tags", []),
        "last_modified": m.get("lastModified"),
    } for m in models]
