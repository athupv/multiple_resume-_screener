import re
from typing import Dict, Any, Optional
from app.utils.text_cleaner import clean_text


nlp = None
try:
    import spacy
    try:
        nlp = spacy.load("en_core_web_sm")
    except Exception:

        pass
except ImportError:
    pass


EMAIL_REGEX = re.compile(r'[\w\.-]+@[\w\.-]+\.\w+')

PHONE_REGEX = re.compile(r'(?:(?:\+?([1-9]|[0-9]{2,3}))?[-.\s]?)?(?:\(?([0-9]{3})\)?[-.\s]?)?([0-9]{3})[-.\s]?([0-9]{4})\b')

def extract_email(text: str) -> Optional[str]:
    match = EMAIL_REGEX.search(text)
    return match.group(0) if match else None

def extract_phone(text: str) -> Optional[str]:
    match = PHONE_REGEX.search(text)
    if match:
        groups = [g for g in match.groups() if g]
        return "-".join(groups) if len(groups) > 1 else match.group(0)
    return None

def extract_name(text: str) -> str:
    """
    Extracts name from text. Tries spaCy PERSON entity first,
    then falls back to clean first-line heuristic.
    """
    if nlp:
        doc = nlp(text[:500])
        for ent in doc.ents:
            if ent.label_ == "PERSON":
                cleaned_name = ent.text.strip().replace("\n", " ")

                if len(cleaned_name.split()) >= 2 and "@" not in cleaned_name and not any(char.isdigit() for char in cleaned_name):
                    return cleaned_name


    lines = [line.strip() for line in text.split("\n") if line.strip()]
    ignore_keywords = ["curriculum", "resume", "vitae", "contact", "email", "phone", "profile", "summary", "experience", "education"]
    for line in lines[:5]:
        if "@" in line or any(char.isdigit() for char in line) or len(line) < 3 or len(line) > 50:
            continue
        if any(keyword in line.lower() for keyword in ignore_keywords):
            continue
        return line

    return "Candidate Profile"

def extract_experience_years(text: str) -> float:
    """
    Estimates total years of experience.
    1. Looks for direct statement phrases ("5+ years of experience").
    2. Sums non-overlapping year ranges ("2018-2022", "2020 to Present").
    """

    exp_statements = re.findall(r'(\d+(?:\.\d+)?)\+?\s*years?\s*(?:of)?\s*experience', text, re.IGNORECASE)
    if exp_statements:
        try:
            return float(exp_statements[0])
        except ValueError:
            pass


    year_range_pattern = r'\b(20\d{2}|19\d{2})\s*[-–—\btob]+\s*(20\d{2}|19\d{2}|present|current|now)\b'
    matches = re.findall(year_range_pattern, text, re.IGNORECASE)
    
    current_year = 2026
    intervals = []
    
    for start, end in matches:
        start_year = int(start)
        if end.lower() in ["present", "current", "now"]:
            end_year = current_year
        else:
            end_year = int(end)
            
        duration = end_year - start_year
        if 0 < duration < 50:
            intervals.append((start_year, end_year))

    if intervals:

        intervals.sort(key=lambda x: x[0])
        merged = [intervals[0]]
        for current in intervals[1:]:
            prev = merged[-1]
            if current[0] <= prev[1]:
                merged[-1] = (prev[0], max(prev[1], current[1]))
            else:
                merged.append(current)
        total_years = sum(float(end - start) for start, end in merged)
        return total_years

    return 0.0

def extract_education(text: str) -> str:
    """
    Extracts education text snippet based on structural section markers or degree keywords.
    """
    lines = text.split("\n")
    education_lines = []
    in_edu_section = False
    
    edu_headers = ["education", "academic qualification", "academic history", "qualification", "studies"]
    section_break_headers = ["experience", "work history", "employment", "project", "skill", "certification", "award", "languages", "interests"]
    
    for line in lines:
        clean_line = line.strip()
        if not clean_line:
            continue
            
        if any(h in clean_line.lower() for h in edu_headers) and len(clean_line) < 30:
            in_edu_section = True
            education_lines.append(clean_line)
            continue
            
        if in_edu_section and any(sb in clean_line.lower() for sb in section_break_headers) and len(clean_line) < 30:
            break
            
        if in_edu_section:
            education_lines.append(clean_line)
            

    if not education_lines or len(education_lines) <= 1:
        degree_keywords = ["bachelor", "master", "phd", "degree", "university", "college", "b.s", "m.s", "b.tech", "m.tech", "bba", "mba", "b.sc", "m.sc"]
        for line in lines:
            clean_line = line.strip()
            if any(dk in clean_line.lower() for dk in degree_keywords) and len(clean_line) < 150:
                education_lines.append(clean_line)
                
    return "\n".join(education_lines[:10]) if education_lines else "Education details not specified"

def parse_resume(raw_text: str) -> Dict[str, Any]:
    cleaned = clean_text(raw_text)
    
    email = extract_email(cleaned)
    phone = extract_phone(cleaned)
    name = extract_name(raw_text)
    experience = extract_experience_years(cleaned)
    education = extract_education(raw_text)
    
    return {
        "full_name": name,
        "email": email,
        "phone": phone,
        "experience_years": experience,
        "education": education,
        "extracted_text": cleaned
    }
