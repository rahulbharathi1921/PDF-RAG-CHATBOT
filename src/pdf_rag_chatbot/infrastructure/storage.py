import tempfile
from pathlib import Path


def persist_uploaded_pdf(file_name: str, content: bytes) -> Path:
    suffix = Path(file_name).suffix or ".pdf"
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as handle:
        handle.write(content)
        return Path(handle.name)


def cleanup_temp_file(path: Path) -> None:
    path.unlink(missing_ok=True)

