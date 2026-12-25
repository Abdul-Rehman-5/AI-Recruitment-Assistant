import pytest

from backend.services.skill_matcher import compare_skills, extract_skills


@pytest.mark.parametrize("text, skills", [
    ("JavaScript", set()),
    ("GitHub", {"github"}),
    ("MySQL and PostgreSQL", {"mysql", "postgresql"}),
    ("Java, Git/GitHub (SQL).", {"java", "git", "github", "sql"}),
    ("Python3, C++17 and scikit-learn", {"python", "c++", "scikit-learn"})
])
def test_only_whole_skills_count(text, skills):
    assert set(extract_skills(text)) == skills


def test_matched_and_missing_skills():
    resume = extract_skills("Python, TensorFlow and SQL")
    job = extract_skills("We need Python, TensorFlow, SQL and Docker")

    result = compare_skills(resume, job)

    assert set(result["matched"]) == {"python", "tensorflow", "sql"}
    assert result["missing"] == ["docker"]
    assert result["skill_score"] == 75


@pytest.mark.parametrize("resume, job, matched, missing", [
    ("MySQL", "SQL", ["sql"], []),
    ("PostgreSQL", "SQL", ["sql"], []),
    ("GitHub", "Git", ["git"], []),
    ("MySQL", "MySQL", ["mysql"], []),
    ("SQL", "MySQL", [], ["mysql"]),
    ("Git", "GitHub", [], ["github"]),
    ("JavaScript", "Java", [], ["java"])
])
def test_a_specific_skill_covers_the_general_one_only(resume, job, matched, missing):
    result = compare_skills(extract_skills(resume), extract_skills(job))

    assert (result["matched"], result["missing"]) == (matched, missing)
