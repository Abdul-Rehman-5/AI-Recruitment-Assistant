import asyncio
import io

import pytest
from fastapi import UploadFile
from reportlab.pdfgen.canvas import Canvas

from backend.routes import analyze


@pytest.mark.parametrize("filename", ["resume.pdf", "../../escaped.pdf"])
def test_upload_is_read_but_never_saved(filename, tmp_path, monkeypatch):
    monkeypatch.setattr(analyze, "analyze_candidate", lambda *args: {})
    monkeypatch.setattr(analyze, "generate_interview_questions", lambda *args: {})
    work_dir = tmp_path / "a" / "b"
    (work_dir / "uploads").mkdir(parents=True)
    monkeypatch.chdir(work_dir)

    pdf = io.BytesIO()
    canvas = Canvas(pdf)
    canvas.drawString(72, 720, "Python SQL Docker")
    canvas.save()
    pdf.seek(0)

    result = asyncio.run(
        analyze.analyze_resume(UploadFile(file=pdf, filename=filename), "Python SQL Docker")
    )

    assert set(result["matched_skills"]) == {"python", "sql", "docker"}
    assert [p for p in tmp_path.rglob("*") if p.is_file()] == []
