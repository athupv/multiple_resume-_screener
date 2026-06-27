from typing import Dict, Any, List
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from app.services.skill_extractor import extract_skills
from app.utils.text_cleaner import normalize_skills_text

def extract_jd_skills(jd_text: str, explicit_skills: str = None) -> List[str]:
    """
    Extracts all required skills from job description text and combines them with
    any explicitly defined skills.
    """
    extracted = set(extract_skills(jd_text))
    if explicit_skills:
        for s in explicit_skills.split(","):
            s_clean = s.strip().lower()
            if s_clean:
                extracted.add(s_clean)
    return sorted(list(extracted))

def match_skills(candidate_skills: List[str], jd_skills: List[str]) -> Dict[str, List[str]]:
    """
    Compares candidate skills against job description required skills.
    Returns lists of matched and missing skills.
    """
    cand_set = set(candidate_skills)
    jd_set = set(jd_skills)
    
    matched = cand_set.intersection(jd_set)
    missing = jd_set.difference(cand_set)
    
    return {
        "matched_skills": sorted(list(matched)),
        "missing_skills": sorted(list(missing))
    }

def calculate_text_similarity(resume_text: str, jd_text: str) -> float:
    """
    Calculates the TF-IDF Cosine Similarity between resume text and JD text.
    Returns similarity between 0.0 and 1.0.
    """
    if not resume_text or not jd_text:
        return 0.0
        
    try:
        norm_resume = normalize_skills_text(resume_text)
        norm_jd = normalize_skills_text(jd_text)
        

        if not norm_resume.strip() or not norm_jd.strip():
            return 0.0
            
        vectorizer = TfidfVectorizer()
        tfidf = vectorizer.fit_transform([norm_resume, norm_jd])
        
        sim = cosine_similarity(tfidf[0:1], tfidf[1:2])
        return float(sim[0][0])
    except Exception as e:
        print(f"Error calculating text similarity: {e}")
        return 0.0
