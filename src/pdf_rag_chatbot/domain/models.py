from dataclasses import dataclass


@dataclass(slots=True)
class AppConfig:
    openai_api_key: str
    embedding_model: str
    temperature: float
    chunk_size: int
    chunk_overlap: int

