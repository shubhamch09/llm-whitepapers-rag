"""Catalogue of whitepapers for 10 leading AI models (public arXiv PDFs)."""

PAPERS = [
    {"model": "GPT-4", "org": "OpenAI", "year": 2023, "arxiv_id": "2303.08774",
     "title": "GPT-4 Technical Report"},
    {"model": "Gemini", "org": "Google DeepMind", "year": 2023, "arxiv_id": "2312.11805",
     "title": "Gemini: A Family of Highly Capable Multimodal Models"},
    {"model": "Llama 2", "org": "Meta", "year": 2023, "arxiv_id": "2307.09288",
     "title": "Llama 2: Open Foundation and Fine-Tuned Chat Models"},
    {"model": "Llama 3", "org": "Meta", "year": 2024, "arxiv_id": "2407.21783",
     "title": "The Llama 3 Herd of Models"},
    {"model": "Mistral 7B", "org": "Mistral AI", "year": 2023, "arxiv_id": "2310.06825",
     "title": "Mistral 7B"},
    {"model": "Mixtral 8x7B", "org": "Mistral AI", "year": 2024, "arxiv_id": "2401.04088",
     "title": "Mixtral of Experts"},
    {"model": "Gemma", "org": "Google DeepMind", "year": 2024, "arxiv_id": "2403.08295",
     "title": "Gemma: Open Models Based on Gemini Research and Technology"},
    {"model": "Phi-3", "org": "Microsoft", "year": 2024, "arxiv_id": "2404.14219",
     "title": "Phi-3 Technical Report: A Highly Capable Language Model Locally on Your Phone"},
    {"model": "Qwen2.5", "org": "Alibaba", "year": 2024, "arxiv_id": "2412.15115",
     "title": "Qwen2.5 Technical Report"},
    {"model": "DeepSeek-V3", "org": "DeepSeek", "year": 2024, "arxiv_id": "2412.19437",
     "title": "DeepSeek-V3 Technical Report"},
]


def pdf_url(paper: dict) -> str:
    return f"https://arxiv.org/pdf/{paper['arxiv_id']}"
