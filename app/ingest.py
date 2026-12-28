"""Ingestion pipeline: load whitepaper PDFs, chunk, embed, store in ChromaDB."""
from pathlib import Path

from langchain_chroma import Chroma
from langchain_community.document_loaders import PyPDFLoader, WebBaseLoader
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.config import settings


def get_vector_store() -> Chroma:
    embeddings = HuggingFaceEmbeddings(model_name=settings.embedding_model)
    return Chroma(
        collection_name=settings.collection,
        embedding_function=embeddings,
        persist_directory=settings.chroma_dir,
    )


def _split(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=settings.chunk_size,
        chunk_overlap=settings.chunk_overlap,
        separators=["\n\n", "\n", ". ", " ", ""],
    )
    return splitter.split_documents(documents)


def ingest_pdf(path: str | Path, model: str | None = None) -> int:
    """Ingest a local PDF. Returns the number of chunks stored."""
    docs = PyPDFLoader(str(path)).load()
    for doc in docs:
        doc.metadata.setdefault("source", Path(path).name)
        if model:
            doc.metadata["model"] = model
    chunks = _split(docs)
    get_vector_store().add_documents(chunks)
    return len(chunks)


def ingest_url(url: str) -> int:
    """Ingest a public web page (e.g. an RBI notification page)."""
    docs = WebBaseLoader(url).load()
    for doc in docs:
        doc.metadata.setdefault("source", url)
    chunks = _split(docs)
    get_vector_store().add_documents(chunks)
    return len(chunks)
