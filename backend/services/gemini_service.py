import os
import re
import json
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)


def _parse_json(text: str) -> dict:
    """
    Robustly extract JSON from Gemini output.
    Handles: ```json fences, ``` fences,
    leading/trailing prose, and raw JSON.
    """
    text = text.strip()

    # Strip ```json ... ``` or ``` ... ```
    text = re.sub(
        r"^```(?:json)?\s*",
        "",
        text,
        flags=re.IGNORECASE
    )
    text = re.sub(r"\s*```$", "", text)
    text = text.strip()

    # If there's still prose before the first {
    # find the first { and last } and extract
    start = text.find("{")
    end   = text.rfind("}")

    if start != -1 and end != -1 and end > start:
        text = text[start:end + 1]

    return json.loads(text)


def analyze_candidate(
    resume_text,
    job_description,
    ats_score
):
    prompt = f"""
You are an expert AI recruiter.

Resume:
{resume_text}

Job Description:
{job_description}

ATS Score:
{ats_score}

Return ONLY valid JSON with no extra text.

Format:

{{
    "strengths": [
        "strength 1",
        "strength 2",
        "strength 3"
    ],

    "weaknesses": [
        "weakness 1",
        "weakness 2"
    ],

    "recommendations": [
        "recommendation 1",
        "recommendation 2"
    ],

    "hiring_assessment":
        "Short final assessment"
}}

Return JSON only. No markdown. No explanation.
"""

    try:

        response = model.generate_content(prompt)
        return _parse_json(response.text)

    except Exception as e:

        print("Gemini Analysis Error:", str(e))

        # Never invent an assessment: a recruiter could take it for a real one
        return {
            "strengths": [],
            "weaknesses": [],
            "recommendations": [],
            "hiring_assessment":
                "AI analysis is not available right now. The scores do not depend on it."
        }


def generate_interview_questions(
    resume_text,
    job_description
):
    prompt = f"""
You are a senior technical recruiter.

Resume:
{resume_text}

Job Description:
{job_description}

Generate tailored interview questions based strictly on the candidate's resume and the job description.

Return ONLY valid JSON with no extra text, no markdown, no explanation.

Format:

{{
    "technical": [
        "Question 1",
        "Question 2",
        "Question 3",
        "Question 4",
        "Question 5"
    ],
    "project": [
        "Question 1",
        "Question 2",
        "Question 3"
    ],
    "behavioral": [
        "Question 1",
        "Question 2"
    ]
}}

Return JSON only. No markdown. No explanation.
"""

    try:

        response = model.generate_content(prompt)
        return _parse_json(response.text)

    except Exception as e:

        print("Interview Question Error:", str(e))

        return {
            "technical": [],
            "project": [],
            "behavioral": []
        }
