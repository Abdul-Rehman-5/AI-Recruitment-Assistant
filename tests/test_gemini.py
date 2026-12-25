from types import SimpleNamespace

import pytest

from backend.services import gemini_service


@pytest.fixture
def gemini_is_down(monkeypatch):
    def fail(prompt):
        raise RuntimeError("quota exceeded")

    monkeypatch.setattr(gemini_service, "model", SimpleNamespace(generate_content=fail))


def test_no_invented_assessment_when_gemini_fails(gemini_is_down):
    analysis = gemini_service.analyze_candidate("resume", "job", 50)

    assert analysis["strengths"] == analysis["weaknesses"] == analysis["recommendations"] == []
    assert "not available" in analysis["hiring_assessment"]


def test_no_invented_questions_when_gemini_fails(gemini_is_down):
    questions = gemini_service.generate_interview_questions("resume", "job")

    assert questions == {"technical": [], "project": [], "behavioral": []}
