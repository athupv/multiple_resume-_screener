from app.services.jd_matcher import extract_jd_skills, match_skills, calculate_text_similarity

def test_extract_jd_skills():
    jd_text = "Required: Python Developer with AWS, SQL, and Git knowledge."
    skills = extract_jd_skills(jd_text, explicit_skills="fastapi,docker")
    assert "python" in skills
    assert "aws" in skills
    assert "sql" in skills
    assert "fastapi" in skills
    assert "docker" in skills

def test_match_skills():
    cand_skills = ["python", "sql", "git"]
    jd_skills = ["python", "aws", "docker"]
    matching = match_skills(cand_skills, jd_skills)
    assert matching["matched_skills"] == ["python"]
    assert "aws" in matching["missing_skills"]
    assert "docker" in matching["missing_skills"]

def test_calculate_text_similarity():
    resume = "Python Backend Developer experienced with FastAPI, Postgres and AWS."
    jd = "Looking for a Backend Developer: Python, FastAPI, SQL and AWS."
    similarity = calculate_text_similarity(resume, jd)
    assert 0.0 < similarity <= 1.0
