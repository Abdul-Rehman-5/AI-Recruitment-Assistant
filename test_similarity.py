from backend.services.embedding import model

print(model)
from backend.services.embedding import get_embedding
from backend.services.similarity import calculate_similarity

resume = """
Ahmed Khan

Machine Learning Engineer

Skills:
Python
TensorFlow
SQL
Deep Learning
Neural Networks
Data Analysis
Scikit-Learn

Experience:
Built machine learning and deep learning projects
using Python and TensorFlow.
"""

job_description = """
We are looking for a Machine Learning Engineer.

Requirements:
Python
TensorFlow
Deep Learning
Machine Learning
Scikit-Learn
Experience building AI models.
"""

resume_vector = get_embedding(resume)

jd_vector = get_embedding(job_description)

score = calculate_similarity(
    resume_vector,
    jd_vector
)

print(f"Match Score: {score}%")