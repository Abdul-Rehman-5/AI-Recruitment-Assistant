from fastapi import APIRouter, UploadFile, File, Form
import os

from backend.services.feedback import generate_feedback
from backend.services.skill_matcher import (
    extract_skills,
    compare_skills
)


from backend.services.gemini_service import (
    analyze_candidate
)

from backend.services.candidate_parser import (
    extract_name,
    extract_email,
    extract_phone
)

from backend.services.gemini_service import (
    analyze_candidate,
    generate_interview_questions
)
from backend.services.parser import extract_text_from_pdf
from backend.services.embedding import get_embedding
from backend.services.similarity import calculate_similarity

router = APIRouter()

UPLOAD_DIR = "uploads"

@router.post("/analyze")
async def analyze_resume(
    resume: UploadFile = File(...),
    job_description: str = Form(...)
):
    file_path = os.path.join(
        UPLOAD_DIR,
        resume.filename
    )

    with open(file_path, "wb") as buffer:
        buffer.write(await resume.read())

    resume_text = extract_text_from_pdf(file_path)
    
    candidate_name = extract_name(
    resume_text
    )

    candidate_email = extract_email(
        resume_text
    )

    candidate_phone = extract_phone(
        resume_text
    )

    resume_vector = get_embedding(resume_text)

    jd_vector = get_embedding(job_description)
    
    resume_skills = extract_skills(
    resume_text
    )

    jd_skills = extract_skills(
        job_description
    )

    skill_result = compare_skills(
        resume_skills,
        jd_skills
    )

    score = calculate_similarity(
        resume_vector,
        jd_vector
    )
    
    final_score = (
        skill_result["skill_score"] * 0.6
        ) + (
        float(score) * 0.4
    )
    
    ai_analysis = analyze_candidate(
        resume_text,
        job_description,
        round(final_score, 2)
)
    
    interview_questions = (
    generate_interview_questions(
        resume_text,
        job_description
    )
)
    
    feedback = generate_feedback(
    skill_result["matched"],
    skill_result["missing"],
    round(final_score, 2)
)
    

    return {
    "candidate_name": candidate_name,
    "email": candidate_email,
    "phone": candidate_phone,
    "feedback": feedback,

    "filename": resume.filename,

    "semantic_score": float(score),

    "skill_score":
        skill_result["skill_score"],

    "final_score":
        round(final_score, 2),
        
    "ai_analysis": ai_analysis,
    
    "interview_questions": interview_questions,

    "matched_skills":
        skill_result["matched"],

    "missing_skills":
        skill_result["missing"]
        
}