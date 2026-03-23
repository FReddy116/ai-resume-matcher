import re

def clean_text(text):

    if not text:
        return ""

    text = text.lower()

    text = text.replace("\n", " ")
    text = text.replace("\t", " ")

    text = re.sub(r'[^a-z0-9\s]', ' ', text)

    text = re.sub(r'\s+', ' ', text)
    return text.strip()