import re

def clean_text(text: str) -> str:
    if not text:
        return ""

    text = text.replace("\xa0", " ")

    text = re.sub(r'\r\n|\r', '\n', text)

    text = re.sub(r'[ \t]+', ' ', text)
    text = re.sub(r'\n+', '\n', text)
    return text.strip()

def normalize_skills_text(text: str) -> str:
    """Normalize text specifically for skill matching (lowercased, keeping symbols like +, #, .)."""
    text = clean_text(text).lower()

    text = re.sub(r'[^a-z0-9\s\+\#\-\.]', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()
