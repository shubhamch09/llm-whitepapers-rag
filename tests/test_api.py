"""API tests with the RAG layer mocked out (no embeddings/LLM needed)."""
from unittest.mock import patch

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


def test_ask_returns_answer_and_citations():
    fake = {
        "answer": "Llama 3 uses grouped-query attention [llama-3.pdf p.2].",
        "citations": [{"source": "llama-3.pdf", "page": 2, "snippet": "..."}],
        "mode": "llm",
    }
    with patch("app.main.answer_question", return_value=fake):
        resp = client.post("/ask", json={"question": "What attention mechanism does Llama 3 use?"})
    assert resp.status_code == 200
    assert resp.json()["citations"][0]["source"] == "llama-3.pdf"


def test_ingest_rejects_non_pdf():
    resp = client.post(
        "/ingest/pdf", files={"file": ("notes.txt", b"hello", "text/plain")}
    )
    assert resp.status_code == 400
