from pathlib import Path

from pdf_rag_chatbot.domain.models import AppConfig
from pdf_rag_chatbot.infrastructure.rag import build_qa_chain


def prepare_chain(config: AppConfig, pdf_path: Path):
    return build_qa_chain(config, pdf_path)


def answer_question(qa_chain, prompt: str) -> str:
    result = qa_chain(prompt)
    return result["result"]

