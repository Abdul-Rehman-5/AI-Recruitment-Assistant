"""Stand-ins for Gemini and the embedding model, so the tests need no API key, download or internet."""
import sys
import types
from unittest.mock import MagicMock

google = MagicMock()
sys.modules["google"] = google
sys.modules["google.generativeai"] = google.generativeai

embedding = types.ModuleType("backend.services.embedding")
embedding.get_embedding = lambda text: [1.0, 1.0]
sys.modules["backend.services.embedding"] = embedding
