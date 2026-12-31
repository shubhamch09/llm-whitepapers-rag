"""Ingest all downloaded whitepapers from data/ into ChromaDB.

Run scripts/fetch_papers.py first. Usage: python scripts/ingest_all.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from app.ingest import ingest_pdf
from app.papers import PAPERS

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def main() -> None:
    for paper in PAPERS:
        path = DATA_DIR / f"{paper['model'].replace(' ', '-').lower()}.pdf"
        if not path.exists():
            print(f"Missing {path.name} — run scripts/fetch_papers.py first")
            continue
        chunks = ingest_pdf(path, model=paper["model"])
        print(f"{paper['model']}: {chunks} chunks ingested")


if __name__ == "__main__":
    main()
