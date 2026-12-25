import asyncio
import io
import os
import sys
import tempfile
import types

from fastapi import UploadFile
from reportlab.pdfgen.canvas import Canvas

# Stand-ins for the Gemini API and the embedding model, so this runs offline
gemini = types.ModuleType("gemini_service")
gemini.analyze_candidate = lambda *args: {}
gemini.generate_interview_questions = lambda *args: {}
embedding = types.ModuleType("embedding")
embedding.get_embedding = lambda text: [1.0, 1.0]
sys.modules["backend.services.gemini_service"] = gemini
sys.modules["backend.services.embedding"] = embedding

from backend.routes.analyze import analyze_resume

pdf = io.BytesIO()
canvas = Canvas(pdf)
canvas.drawString(72, 720, "Python SQL Docker")
canvas.save()

with tempfile.TemporaryDirectory() as root:
    work_dir = os.path.join(root, "app")
    os.makedirs(os.path.join(work_dir, "uploads"))
    start_dir = os.getcwd()
    os.chdir(work_dir)

    try:
        for filename in ["resume.pdf", "../../escaped.pdf"]:
            pdf.seek(0)
            result = asyncio.run(
                analyze_resume(
                    UploadFile(file=pdf, filename=filename),
                    "Python SQL Docker"
                )
            )
            assert result["matched_skills"], "resume text was not read"
    finally:
        os.chdir(start_dir)

    written = [name for _, _, files in os.walk(root) for name in files]
    assert not written, f"upload was written to disk: {written}"

print("Upload test passed")
