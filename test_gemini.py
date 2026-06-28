from backend.services.gemini_service import (
    analyze_candidate
)

result = analyze_candidate(
    """
    Python
    Machine Learning
    Deep Learning
    TensorFlow
    """,
    """
    Looking for ML Engineer

    Required Skills:
    Python
    TensorFlow
    Docker
    AWS
    """,
    82
)

print(result)