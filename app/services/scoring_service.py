import re
from typing import Dict, Any, List
from app.services.jd_matcher import calculate_text_similarity

def extract_required_experience_years(jd_text: str) -> float:
    """
    Parses years of experience required from Job Description text using regular expressions.
    """
    pattern = r'(\d+)\+?\s*(?:to\s*\d+\s*)?years?\s+(?:of\s+)?experience'
    match = re.search(pattern, jd_text, re.IGNORECASE)
    if match:
        try:
            return float(match.group(1))
        except ValueError:
            pass
    return 0.0

def extract_required_education_level(jd_text: str) -> int:
    """
    Determines required education level hierarchy:
    PhD/Doctorate -> 4
    Master/MS/MSc/MBA/Postgraduate -> 3
    Bachelor/BS/BSc/BTech/Graduate -> 2
    Other/Diploma -> 1
    """
    text_lower = jd_text.lower()
    if any(k in text_lower for k in ["phd", "ph.d", "doctorate"]):
        return 4
    if any(k in text_lower for k in ["master", "m.s.", "m.s", "msc", "mba", "postgraduate"]):
        return 3
    if any(k in text_lower for k in ["bachelor", "b.s.", "b.s", "bsc", "btech", "b.tech", "graduate"]):
        return 2
    return 1

def determine_candidate_education_level(education_text: str) -> int:
    text_lower = education_text.lower()
    if any(k in text_lower for k in ["phd", "ph.d", "doctorate"]):
        return 4
    if any(k in text_lower for k in ["master", "m.s.", "m.s", "msc", "mba", "postgraduate"]):
        return 3
    if any(k in text_lower for k in ["bachelor", "b.s.", "b.s", "bsc", "btech", "b.tech", "graduate"]):
        return 2
    return 1

def calculate_match_scores(
    candidate_skills: List[str],
    jd_skills: List[str],
    candidate_experience: float,
    jd_text: str,
    candidate_education_text: str,
    candidate_raw_text: str
) -> Dict[str, Any]:
    """
    Calculates detailed matching scores according to the requirements:
    - Skills (50)
    - Experience (20)
    - Education (10)
    - Certifications / Tools (10)
    - Text Similarity (10)
    Total = 100
    """

    skill_score = 50.0
    if jd_skills:
        matched_set = set(candidate_skills).intersection(set(jd_skills))
        skill_score = (len(matched_set) / len(jd_skills)) * 50.0
        

    required_exp = extract_required_experience_years(jd_text)
    if required_exp > 0.0:
        if candidate_experience >= required_exp:
            experience_score = 20.0
        else:
            experience_score = (candidate_experience / required_exp) * 20.0
    else:

        experience_score = 20.0
        

    required_edu = extract_required_education_level(jd_text)
    cand_edu = determine_candidate_education_level(candidate_education_text)
    if cand_edu >= required_edu:
        education_score = 10.0
    else:
        education_score = (cand_edu / required_edu) * 10.0
        

    cert_keywords = ["certif", "certific", "certified", "pmp", "scrum", "aws", "azure", "gcp", "docker", "kubernetes", "git"]
    jd_certs = [k for k in cert_keywords if k in jd_text.lower()]
    if jd_certs:
        cand_matched_certs = [k for k in jd_certs if k in candidate_raw_text.lower()]
        cert_score = (len(cand_matched_certs) / len(jd_certs)) * 10.0
    else:
        cand_matched_certs = [k for k in cert_keywords if k in candidate_raw_text.lower()]
        cert_score = min(len(cand_matched_certs) * 2.0, 10.0)
        

    similarity = calculate_text_similarity(candidate_raw_text, jd_text)
    similarity_score = similarity * 10.0
    
    total_score = skill_score + experience_score + education_score + cert_score + similarity_score
    
    return {
        "skill_score": round(skill_score, 2),
        "experience_score": round(experience_score, 2),
        "education_score": round(education_score, 2),
        "cert_score": round(cert_score, 2),
        "similarity_score": round(similarity_score, 2),
        "total_score": round(total_score, 2)
    }
