import os

from pdf_extractor import extract_text_from_pdf
from section_extractor import extract_sections
from text_cleaner import clean_text
from job_description_extractor import extract_job_description
from resume_matcher import match_resumes


def main():

    resumes_folder = "resumes"
    job_description_path = "job_description.txt"

    job_text = extract_job_description(job_description_path)

    print("\n===============================")
    print("JOB DESCRIPTION")
    print("===============================")
    print(job_text)
    print("\n")

    resume_texts = []
    resume_names = []

    files = os.listdir(resumes_folder)

    for file in files:

        if file.endswith(".pdf"):

            pdf_path = os.path.join(resumes_folder, file)

            print("Processing Resume:", file)

            resume_text = extract_text_from_pdf(pdf_path)

            sections = extract_sections(resume_text)

            skills = clean_text(sections["skills"])
            experience = clean_text(sections["experience"])
            certifications = clean_text(sections["certifications"])

            combined_text = skills + " " + experience + " " + certifications

            # Store for matching
            resume_texts.append(combined_text)
            resume_names.append(file)

    results = match_resumes(
        job_text,
        resume_texts,
        resume_names
    )

    print("TOP MATCHING RESUMES")

    for r in results[:3]:
        print(r["resume"], "->", round(r["score"] * 100, 2), "%")


if __name__ == "__main__":
    main()