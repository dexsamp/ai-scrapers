# 🤖 AI Scrapers

Kumpulan scraper ringan untuk mengumpulkan **data AI dari sumber publik**: paper riset, model open-source, harga model API, repo trending, diskusi, dan berita.

Semua sumber memakai **API/RSS publik resmi** (bukan login, bukan paywall, bukan data pribadi), dengan jeda antar-request supaya sopan ke server sumber.

## Daftar sumber

| Command | Sumber | Data yang diambil |
| :--- | :--- | :--- |
| `arxiv` | arXiv API | Paper terbaru: judul, abstrak, penulis, kategori, link PDF |
| `hf` | Hugging Face Hub API | Model: download, likes, pipeline, tags |
| `openrouter` | OpenRouter API | Model & harga per token (bisa filter gratis) |
| `github` | GitHub Search API | Repo AI trending berdasarkan stars |
| `hn` | Hacker News Algolia API | Diskusi AI terbaru: poin, komentar |
| `rss` | RSS/Atom | Berita AI (TechCrunch, The Verge, MIT News, atau URL sendiri) |

## Instalasi

```bash
git clone https://github.com/dexsamp/ai-scrapers.git
cd ai-scrapers
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Pemakaian

```bash
# Paper AI terbaru
python main.py arxiv --query "cat:cs.AI" --limit 50

# Paper spesifik topik
python main.py arxiv --query "cat:cs.LG AND abs:diffusion" --limit 20 --out data/diffusion.jsonl

# Model Hugging Face paling populer
python main.py hf --search whisper --limit 30

# Model gratis di OpenRouter
python main.py openrouter --free

# Repo AI yang baru muncul seminggu terakhir
python main.py github --query "topic:llm" --days 7
```

> `github` memakai rate limit kecil untuk request tanpa login. Kalau kena 403 rate limit, isi `GITHUB_TOKEN` (personal access token) di environment.

# Diskusi Hacker News
python main.py hn --query "local llm"

# Berita AI
python main.py rss --feed techcrunch-ai
python main.py rss --url https://contoh.com/feed.xml --out data/feed.jsonl
```

Setiap command menulis **dua file** sekaligus: `data/<nama>.jsonl` dan `data/<nama>.csv`.
Nama file bisa diatur dengan `--out`.

## Format output

Contoh satu baris JSONL dari `hf`:

```json
{"id": "openai/whisper-large-v3", "author": "openai", "downloads": 1234567, "likes": 4000, "pipeline": "automatic-speech-recognition", "tags": ["transformers", "pytorch"], "last_modified": "2026-01-01T00:00:00.000Z"}
```

## Etika & batasan

- Hanya mengambil **data publik** dari endpoint resmi; tidak menembus login, paywall, atau file privat.
- Ada jeda bawaan antar-request (1 detik; 2–3 detik untuk arXiv/GitHub) dan User-Agent yang jelas.
- Tetap patuhi [robots.txt](https://www.robotstxt.org/) dan Terms of Service tiap sumber; gunakan untuk riset/personal dengan wajar.
- Jangan dipakai untuk mengambil data pribadi, menyalin konten berhak cipta secara utuh, atau membebani server sumber.

## Lisensi

[MIT](LICENSE) © 2026 DexSamp
