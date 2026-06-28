def generate_feedback(
    matched_skills,
    missing_skills,
    final_score
):

    feedback = []

    if final_score >= 85:
        feedback.append(
            "Excellent match for the position."
        )

    elif final_score >= 70:
        feedback.append(
            "Good match, but some improvements can be made."
        )

    else:
        feedback.append(
            "Candidate needs additional skills to improve suitability."
        )

    for skill in missing_skills:

        feedback.append(
            f"Consider learning or highlighting: {skill}"
        )

    if "github" not in matched_skills:
        feedback.append(
            "Add GitHub projects to strengthen the profile."
        )

    if "docker" not in matched_skills:
        feedback.append(
            "Docker knowledge can improve employability."
        )

    return feedback