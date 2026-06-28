from backend.services.skill_matcher import (
    extract_skills,
    compare_skills
)

resume = """
Python
TensorFlow
SQL
Docker
Machine Learning
"""

job_description = """
Looking for ML Engineer

Skills:
Python
TensorFlow
SQL
Docker
"""

resume_skills = extract_skills(
    resume
)

jd_skills = extract_skills(
    job_description
)

result = compare_skills(
    resume_skills,
    jd_skills
)

print(result)