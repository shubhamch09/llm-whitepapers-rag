"""Download the 10 model whitepapers from arXiv into data/.

Usage: python scripts/fetch_papers.py
"""
import sys
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from app.papers import PAPERS, pdf_url

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
HEADERS = {"User-Agent": "llm-whitepapers-rag/1.0 (personal learning project)"}


def main() -> None:
    DATA_DIR.mkdir(exist_ok=True)
    for paper in PAPERS:
        dest = DATA_DIR / f"{paper['model'].replace(' ', '-').lower()}.pdf"
        if dest.exists():
            print(f"Skip (exists): {dest.name}")
            continue
        resp = requests.get(pdf_url(paper), headers=HEADERS, timeout=120)
        resp.raise_for_status()
        dest.write_bytes(resp.content)
        print(f"Saved {dest.name} ({len(resp.content) // 1024} KB)")


if __name__ == "__main__":
    main()
