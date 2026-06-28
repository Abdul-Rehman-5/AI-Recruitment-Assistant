import re

def extract_email(text):

    pattern = r'[\w\.-]+@[\w\.-]+\.\w+'

    match = re.search(
        pattern,
        text
    )

    return match.group() if match else None


def extract_phone(text):

    pattern = r'(\+92\d{10}|03\d{9})'

    match = re.search(
        pattern,
        text
    )

    return match.group() if match else None

def extract_name(text):

    lines = text.split("\n")

    for line in lines:

        line = line.strip()

        if len(line.split()) >= 2:

            if (
                "@" not in line
                and len(line) < 50
            ):
                return line

    return "Unknown Candidate"