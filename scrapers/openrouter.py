"""Daftar model dan harga dari OpenRouter (API publik)."""

from .base import Client

API = "https://openrouter.ai/api/v1/models"


def fetch(free_only=False, limit=0):
    data = Client().get_json(API).get("data", [])
    rows = []
    for model in data:
        pricing = model.get("pricing") or {}
        row = {
            "id": model.get("id"),
            "name": model.get("name"),
            "context_length": model.get("context_length"),
            "prompt_usd_per_token": pricing.get("prompt"),
            "completion_usd_per_token": pricing.get("completion"),
            "modality": (model.get("architecture") or {}).get("modality"),
        }
        if free_only and row["prompt_usd_per_token"] not in ("0", 0, None):
            continue
        rows.append(row)
    return rows[:limit] if limit else rows
