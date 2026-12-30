"""Retrieval-augmented generation over AI model whitepapers.

Answers are grounded in retrieved chunks and always returned with citations.
If no local LLM (Ollama) is reachable, an extractive fallback returns the
most relevant passages so the API still works end to end.
"""
import requests

from app.config import settings
from app.ingest import get_vector_store

PROMPT_TEMPLATE = """You are an assistant answering questions about leading AI models, based on their official whitepapers/technical reports. When comparing models, structure the answer model by model.
Answer ONLY from the context below. If the context does not contain the answer, say so clearly.
Cite the source document for every claim using [source] markers.

Context:
{context}

Question: {question}

Answer:"""


def _retrieve(question: str, model: str | None = None):
    store = get_vector_store()
    if model:
        return store.similarity_search(question, k=settings.top_k, filter={"model": model})
    return store.similarity_search(question, k=settings.top_k)


def _format_context(docs) -> str:
    parts = []
    for doc in docs:
        source = doc.metadata.get("source", "unknown")
        page = doc.metadata.get("page")
        label = f"{source} p.{page + 1}" if isinstance(page, int) else source
        parts.append(f"[{label}]\n{doc.page_content}")
    return "\n\n".join(parts)


def _call_ollama(prompt: str) -> str | None:
    try:
        resp = requests.post(
            f"{settings.ollama_base_url}/api/generate",
            json={"model": settings.ollama_model, "prompt": prompt, "stream": False},
            timeout=120,
        )
        resp.raise_for_status()
        return resp.json().get("response", "").strip()
    except requests.RequestException:
        return None


def answer_question(question: str, model: str | None = None) -> dict:
    docs = _retrieve(question, model=model)
    if not docs:
        return {"answer": "No documents have been ingested yet.", "citations": []}

    citations = [
        {
            "source": d.metadata.get("source", "unknown"),
            "page": (d.metadata["page"] + 1) if isinstance(d.metadata.get("page"), int) else None,
            "snippet": d.page_content[:300],
        }
        for d in docs
    ]
    prompt = PROMPT_TEMPLATE.format(context=_format_context(docs), question=question)
    llm_answer = _call_ollama(prompt)
    if llm_answer:
        return {"answer": llm_answer, "citations": citations, "mode": "llm"}
    # Extractive fallback: return the top passages verbatim.
    fallback = "\n\n".join(d.page_content.strip() for d in docs[:2])
    return {"answer": fallback, "citations": citations, "mode": "extractive-fallback"}
