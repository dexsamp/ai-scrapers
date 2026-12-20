#!/usr/bin/env python3
"""CLI untuk mengumpulkan data AI dari sumber publik."""

import argparse

from scrapers import arxiv, github, hackernews, huggingface, openrouter, rss
from scrapers.base import save


def build_parser():
    parser = argparse.ArgumentParser(description="Kumpulkan data AI dari sumber publik.")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("arxiv", help="Paper terbaru dari arXiv")
    p.add_argument("--query", default="cat:cs.AI", help="Query arXiv, mis. 'cat:cs.LG AND abs:diffusion'")
    p.add_argument("--limit", type=int, default=25)
    p.add_argument("--out", default="data/arxiv.jsonl")

    p = sub.add_parser("hf", help="Model dari Hugging Face Hub")
    p.add_argument("--search", default="")
    p.add_argument("--limit", type=int, default=30)
    p.add_argument("--out", default="data/huggingface.jsonl")

    p = sub.add_parser("openrouter", help="Daftar model & harga OpenRouter")
    p.add_argument("--free", action="store_true", help="Hanya model gratis")
    p.add_argument("--out", default="data/openrouter.jsonl")

    p = sub.add_parser("github", help="Repo AI yang lagi naik di GitHub")
    p.add_argument("--query", default="topic:ai")
    p.add_argument("--days", type=int, default=30, help="Dibuat dalam N hari terakhir (0 = tanpa filter)")
    p.add_argument("--limit", type=int, default=30)
    p.add_argument("--out", default="data/github.jsonl")

    p = sub.add_parser("hn", help="Diskusi Hacker News")
    p.add_argument("--query", default="AI")
    p.add_argument("--limit", type=int, default=30)
    p.add_argument("--out", default="data/hackernews.jsonl")

    p = sub.add_parser("rss", help="Berita AI dari RSS")
    p.add_argument("--feed", choices=sorted(rss.FEEDS), default="techcrunch-ai")
    p.add_argument("--url", default=None, help="URL feed kustom")
    p.add_argument("--limit", type=int, default=25)
    p.add_argument("--out", default="data/rss.jsonl")

    return parser


def main():
    args = build_parser().parse_args()
    if args.command == "arxiv":
        rows = arxiv.fetch(query=args.query, limit=args.limit)
    elif args.command == "hf":
        rows = huggingface.fetch(search=args.search, limit=args.limit)
    elif args.command == "openrouter":
        rows = openrouter.fetch(free_only=args.free)
    elif args.command == "github":
        rows = github.fetch(query=args.query, days=args.days, limit=args.limit)
    elif args.command == "hn":
        rows = hackernews.fetch(query=args.query, limit=args.limit)
    else:
        rows = rss.fetch(feed=args.feed, url=args.url, limit=args.limit)
    save(rows, args.out)


if __name__ == "__main__":
    main()
