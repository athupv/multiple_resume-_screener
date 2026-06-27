from app.services.scoring_service import (
    extract_required_experience_years,
    extract_required_education_level,
    calculate_match_scores
)

def test_extract_required_experience():
    text = "We require at least 3+ years of experience in backend development."
    assert extract_required_experience_years(text) == 3.0

def test_extract_required_education():
    text = "Candidates must hold a Master's degree in Engineering."
    assert extract_required_education_level(text) == 3

def test_calculate_match_scores():
    cand_skills = ["python", "sql"]
    jd_skills = ["python", "aws", "docker"]
    
    scores = calculate_match_scores(
        candidate_skills=cand_skills,
        jd_skills=jd_skills,
        candidate_experience=5.0,
        jd_text="Requires 3 years of experience. Master preferred.",
        candidate_education_text="Completed Master in Science.",
        candidate_raw_text="Python and SQL developer certified in AWS."
    )
    
    assert scores["skill_score"] > 0
    assert scores["experience_score"] == 20.0
    assert scores["education_score"] == 10.0
    assert scores["total_score"] > 40.0
