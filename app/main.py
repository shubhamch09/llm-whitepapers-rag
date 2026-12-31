"""FastAPI entry point for the LLM Whitepapers RAG."""
import shutil
import tempfile
from pathlib import Path

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from pydantic import BaseModel, Field

from app.ingest import ingest_pdf, ingest_url
from app.papers import PAPERS, pdf_url
from app.rag import answer_question

app = FastAPI(
    title="LLM Whitepapers RAG",
    description="Ask and compare questions across the whitepapers of 10 leading AI models, with citations.",
    version="1.0.0",
)


class AskRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=3,
        examples=["Compare the context window and architecture of Llama 3 and Mistral 7B"],
    )
    model: str | None = Field(
        default=None,
        description="Optional: restrict retrieval to one model, e.g. 'Llama 3'",
    )


class IngestUrlRequest(BaseModel):
    url: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/papers")
def papers():
    """The 10 model whitepapers this system is built over."""
    return [{**p, "pdf_url": pdf_url(p)} for p in PAPERS]


@app.post("/ingest/pdf")
async def ingest_pdf_endpoint(
    file: UploadFile = File(...), model: str | None = Form(default=None)
):
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported")
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        shutil.copyfileobj(file.file, tmp)
        tmp_path = Path(tmp.name)
    try:
        chunks = ingest_pdf(tmp_path, model=model)
    finally:
        tmp_path.unlink(missing_ok=True)
    return {"file": file.filename, "model": model, "chunks_ingested": chunks}


@app.post("/ingest/url")
def ingest_url_endpoint(request: IngestUrlRequest):
    return {"url": request.url, "chunks_ingested": ingest_url(request.url)}


@app.post("/ask")
def ask(request: AskRequest):
    return answer_question(request.question, model=request.model)
