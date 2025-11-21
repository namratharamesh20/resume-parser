import re
import json

# ------------------------
# EMAIL EXTRACTION
# ------------------------
EMAIL_REGEX = re.compile(
    r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]+"
)
def extract_emails(text: str):
    return list(set(EMAIL_REGEX.findall(text)))


# ------------------------
# PHONE NUMBER EXTRACTION
# ------------------------
# Improved Indian + international phone number regex
# FINAL — Best Phone Extractor for Indian + International Formats
PHONE_REGEX = re.compile(
    r"(\+?\d{1,3}[-\s]?)?(\d{10})"
)

def extract_phones(text: str):
    matches = PHONE_REGEX.findall(text)
    cleaned = []

    for match in matches:
        prefix, number = match  # match is a tuple: (prefix, number)
        number = number.strip()

        # Keep only valid Indian 10-digit numbers
        if len(number) == 10:
            cleaned.append(number)

    return list(set(cleaned))




# ------------------------
# LINK EXTRACTORS (LinkedIn, GitHub)
# ------------------------
LINKEDIN_REGEX = re.compile(r"(https?://[^\s]*linkedin[^\s]*)")
GITHUB_REGEX = re.compile(r"(https?://[^\s]*github[^\s]*)")

def extract_links(text: str):
    linkedin = LINKEDIN_REGEX.findall(text)
    github = GITHUB_REGEX.findall(text)
    return {
        "linkedin": list(set(linkedin)),
        "github": list(set(github))
    }


# ------------------------
# SKILLS EXTRACTION
# ------------------------
def load_skills(path="extractor/skills_list.txt"):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return [s.strip().lower() for s in f if s.strip()]
    except:
        return []

def extract_skills(text: str, skills_list):
    text_lower = text.lower()
    found = []
    for skill in skills_list:
        if skill in text_lower:
            found.append(skill)
    return list(set(found))


# ------------------------
# COMBINE EVERYTHING
# ------------------------
def parse_resume(text: str, skills_list):
    return {
        "emails": extract_emails(text),
        "phones": extract_phones(text),
        "links": extract_links(text),
        "skills": extract_skills(text, skills_list)
    }
