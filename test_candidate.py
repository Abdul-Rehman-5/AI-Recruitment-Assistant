from backend.services.candidate_parser import (
    extract_name,
    extract_email,
    extract_phone
)

sample = """
Abdul Rehman

Email:
abdul@gmail.com

Phone:
03001234567
"""

print(extract_name(sample))
print(extract_email(sample))
print(extract_phone(sample))