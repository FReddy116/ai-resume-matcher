import re


def extract_sections(text):

    sections = {
        "skills": [],
        "experience": "",
        "certifications": ""
    }

    # Normalize text
    text = text.lower()

    # Possible skill headings
    skill_headings = [
        "skills",
        "technical skills",
        "other skills",
        "soft skills",
        "core skills",
        "key skills"
    ]

    # Pattern to capture section content
    section_pattern = r"(skills|technical skills|other skills|soft skills|core skills|key skills)(.*?)(experience|education|projects|certifications|$)"

    matches = re.findall(section_pattern, text, re.DOTALL)

    for match in matches:
        skills_content = match[1]
        sections["skills"].append(skills_content)


    # Experience extraction
    experience_pattern = r"(experience|work experience)(.*?)(skills|education|projects|certifications|$)"

    experience_match = re.search(experience_pattern, text, re.DOTALL)

    if experience_match:
        sections["experience"] = experience_match.group(2)


    # Certification extraction
    cert_pattern = r"(certifications|certificates|licenses)(.*?)(skills|experience|education|projects|$)"

    cert_match = re.search(cert_pattern, text, re.DOTALL)

    if cert_match:
        sections["certifications"] = cert_match.group(2)


    # Combine multiple skills sections
    sections["skills"] = " ".join(sections["skills"])

    return sections