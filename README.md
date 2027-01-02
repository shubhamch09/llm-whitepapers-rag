# LLM Whitepapers RAG

A Retrieval-Augmented Generation (RAG) system built over the **official whitepapers / technical reports of 10 leading AI models**. Ask questions across all of them - or restrict to a single model - and get answers grounded in the papers, with citations.

Example questions:

- “Compare the architecture and context window of Llama 3 and Mistral 7B”
- “How does Mixtral’s mixture-of-experts routing work?”
- “What training data and safety evaluations does GPT-4’s report describe?”
- “Which of these models support multilingual input, and how were they evaluated?”

## The 10 Models

| Model | Organisation | Paper |
|---|---|---|
| GPT-4 | OpenAI | [GPT-4 Technical Report](https://arxiv.org/abs/2303.08774) |
| Gemini | Google DeepMind | [Gemini: A Family of Highly Capable Multimodal Models](https://arxiv.org/abs/2312.11805) |
| Llama 2 | Meta | [Llama 2: Open Foundation and Fine-Tuned Chat Models](https://arxiv.org/abs/2307.09288) |
| Llama 3 | Meta | [The Llama 3 Herd of Models](https://arxiv.org/abs/2407.21783) |
| Mistral 7B | Mistral AI | [Mistral 7B](https://arxiv.org/abs/2310.06825) |
| Mixtral 8x7B | Mistral AI | [Mixtral of Experts](https://arxiv.org/abs/2401.04088) |
| Gemma | Google DeepMind | [Gemma: Open Models Based on Gemini Research and Technology](https://arxiv.org/abs/2403.08295) |
| Phi-3 | Microsoft | [Phi-3 Technical Report](https://arxiv.org/abs/2404.14219) |
| Qwen2.5 | Alibaba | [Qwen2.5 Technical Report](https://arxiv.org/abs/2412.15115) |
| DeepSeek-V3 | DeepSeek | [DeepSeek-V3 Technical Report](https://arxiv.org/abs/2412.19437) |

All papers are public on arXiv. `GET /papers` returns this catalogue from the API.

## Architecture

```
arXiv whitepaper PDFs (10 models)
        │
        ▼
  Ingestion (PyPDFLoader) — chunks tagged with model metadata
        │  chunking: RecursiveCharacterTextSplitter (1000 chars, 150 overlap)
        ▼
  Embeddings (sentence-transformers/all-MiniLM-L6-v2)
        │
        ▼
  ChromaDB vector store ──► similarity search (top-k, optional model filter)
        │
        ▼
  Prompt with cited context ──► local LLM via Ollama (Gemma 3 / Phi-4-mini)
        │
        ▼
  FastAPI  /ask  →  answer + citations (source paper + page)
```

If no local LLM is running, the API falls back to returning the most relevant passages verbatim - so it works end to end with zero API keys and zero cost.

## Tech Stack

- **FastAPI** — REST API (`/papers`, `/ingest/pdf`, `/ingest/url`, `/ask`, `/health`)
- **LangChain** — document loaders, text splitting, vector store integration
- **ChromaDB** — persistent vector database with per-model metadata filtering
- **sentence-transformers** — local embeddings
- **Ollama + Gemma 3 / Phi-4-mini** — local LLM inference
- **Docker** support

## Getting Started

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env

# Download the 10 whitepapers from arXiv and ingest them
python scripts/fetch_papers.py
python scripts/ingest_all.py

# Optional but recommended: local LLM
ollama pull gemma3

uvicorn app.main:app --reload
```

Ask a question:

```bash
curl -X POST http://127.0.0.1:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "Compare the context window of Llama 3 and Mistral 7B"}'

# Restrict to one model
curl -X POST http://127.0.0.1:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "How does mixture-of-experts routing work?", "model": "Mixtral 8x7B"}'
```

Interactive API docs: `http://127.0.0.1:8000/docs`

## Project Structure

```
app/
├── main.py       # FastAPI endpoints
├── papers.py     # catalogue of the 10 model whitepapers
├── ingest.py     # PDF/URL loading, chunking, embedding, ChromaDB storage
├── rag.py        # retrieval, prompt construction, LLM call, citations
└── config.py     # environment-based settings
scripts/
├── fetch_papers.py  # download the 10 whitepapers from arXiv
└── ingest_all.py    # ingest all papers with model metadata
tests/
└── test_api.py      # API tests (RAG layer mocked)
```

## Author

**Shubham Chaudhary** — Senior Software Developer | Generative AI & Full Stack
[LinkedIn](https://www.linkedin.com/in/shubham-chaudhary-shubhamch08/) · [GitHub](https://github.com/shubhamch09)
