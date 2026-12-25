from backend.services.candidate_parser import extract_email, extract_name, extract_phone


def test_contact_details_are_found():
    resume = "\nJane Tester\n\nEmail:\njane@example.com\n\nPhone:\n03001234567\n"

    assert extract_name(resume) == "Jane Tester"
    assert extract_email(resume) == "jane@example.com"
    assert extract_phone(resume) == "03001234567"
