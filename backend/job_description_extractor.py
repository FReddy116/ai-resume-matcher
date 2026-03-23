def extract_job_description(file_path):
    
    with open(file_path, "r", encoding="utf-8") as file:
        jd_text = file.read()
    return jd_text
if __name__ == "__main__":
    jd = extract_job_description("job_description.txt")
    print(jd)