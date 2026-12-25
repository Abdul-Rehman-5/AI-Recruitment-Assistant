from backend.services.skill_matcher import compare_skills, extract_skills


def test_matched_and_missing_skills():
    resume = extract_skills("Python, TensorFlow and SQL")
    job = extract_skills("We need Python, TensorFlow, SQL and Docker")

    result = compare_skills(resume, job)

    assert set(result["matched"]) == {"python", "tensorflow", "sql"}
    assert result["missing"] == ["docker"]
    assert result["skill_score"] == 75
