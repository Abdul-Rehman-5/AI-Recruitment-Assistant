import json
import re

with open("data/skills.json", "r") as file:
    SKILLS_DB = json.load(file)

# A job asking for the skill on the left also accepts these on a resume, never the reverse
COVERED_BY = {"sql": {"mysql", "postgresql"}, "git": {"github"}}

def extract_skills(text):
    text = text.lower()

    found_skills = []

    for skill in SKILLS_DB:
        # Whole words only, so JavaScript is not Java. A version may follow, as in Python3 or C++17
        if re.search(rf"(?<![a-z0-9]){re.escape(skill.lower())}(?![a-z])", text):
            found_skills.append(skill)

    return list(set(found_skills))

def compare_skills(
    resume_skills,
    jd_skills
):
    matched = []

    missing = []

    for skill in jd_skills:

        if skill in resume_skills or COVERED_BY.get(skill, set()) & set(resume_skills):
            matched.append(skill)

        else:
            missing.append(skill)

    total = len(jd_skills)

    if total == 0:
        score = 0

    else:
        score = (
            len(matched)
            / total
        ) * 100

    return {
        "matched": matched,
        "missing": missing,
        "skill_score": round(score, 2)
    }