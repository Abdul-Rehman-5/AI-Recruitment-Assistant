from backend.services.pdf_report import generate_pdf_report


def test_markup_from_a_resume_is_printed_not_interpreted():
    markup = '<img src="does-not-exist.png"/> </b> R&D'

    pdf = generate_pdf_report({
        "candidate_name": markup,
        "matched_skills": [markup],
        "missing_skills": [],
        "ai_analysis": {
            "strengths": [markup],
            "weaknesses": [markup],
            "recommendations": [markup],
            "hiring_assessment": markup
        },
        "interview_questions": {"technical": [markup]}
    })

    assert pdf.startswith(b"%PDF")
