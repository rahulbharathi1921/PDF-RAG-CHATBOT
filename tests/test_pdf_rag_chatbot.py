import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from pdf_rag_chatbot.infrastructure.config import load_config
from pdf_rag_chatbot.infrastructure.storage import cleanup_temp_file, persist_uploaded_pdf


class PDFRagChatbotTests(unittest.TestCase):
    def test_load_config_requires_api_key(self) -> None:
        with self.assertRaises(ValueError):
            load_config({})

    def test_temp_storage_round_trip(self) -> None:
        temp_path = persist_uploaded_pdf("sample.pdf", b"pdf-bytes")
        try:
            self.assertTrue(temp_path.exists())
            self.assertEqual(temp_path.suffix, ".pdf")
        finally:
            cleanup_temp_file(temp_path)
        self.assertFalse(temp_path.exists())


if __name__ == "__main__":
    unittest.main()
