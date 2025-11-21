from extractor.text_extract import extract_text
from extractor.parse_rules import (
    extract_emails, extract_phones, extract_links,
    load_skills, extract_skills, parse_resume
)

resume_path = r"C:\Users\Nammu\OneDrive\Documents\Namratha PYA Suite.pdf"

text = extract_text(resume_path)
skills_list = load_skills()

result = parse_resume(text, skills_list)

print("------ PARSED DATA ------")
print(result)
