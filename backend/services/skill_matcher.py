import json

with open("data/skills.json", "r") as file:
    SKILLS_DB = json.load(file)

def extract_skills(text):
    text = text.lower()

    found_skills = []

    for skill in SKILLS_DB:
        if skill.lower() in text:
            found_skills.append(skill)

    return list(set(found_skills))

def compare_skills(
    resume_skills,
    jd_skills
):
    matched = []

    missing = []

    for skill in jd_skills:

        if skill in resume_skills:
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