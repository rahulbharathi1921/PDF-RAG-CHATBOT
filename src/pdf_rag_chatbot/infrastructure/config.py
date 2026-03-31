import os

from pdf_rag_chatbot.domain.models import AppConfig


def load_config(env: dict[str, str] | None = None) -> AppConfig:
    source = env or os.environ
    api_key = source.get("OPENAI_API_KEY", "").strip()
    if not api_key:
        raise ValueError("OPENAI_API_KEY must be set before the app can run.")

    return AppConfig(
        openai_api_key=api_key,
        embedding_model=source.get("PDF_RAG_EMBEDDING_MODEL", "BAAI/bge-base-en"),
        temperature=float(source.get("PDF_RAG_TEMPERATURE", "0.2")),
        chunk_size=int(source.get("PDF_RAG_CHUNK_SIZE", "1000")),
        chunk_overlap=int(source.get("PDF_RAG_CHUNK_OVERLAP", "150")),
    )

