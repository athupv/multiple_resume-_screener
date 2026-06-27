from app.services.resume_parser import (
    extract_email,
    extract_phone,
    extract_name,
    extract_experience_years,
    parse_resume
)

def test_extract_email():
    text = "Contact me at candidate.test@example.com for any opportunities."
    assert extract_email(text) == "candidate.test@example.com"
    assert extract_email("no contact information present") is None

def test_extract_phone():
    text = "Contact: 555-123-4567 or email me."
    phone = extract_phone(text)
    assert phone is not None
    assert "555" in phone

def test_extract_name():
    text = "Alice Johnson\nFull Stack Developer\nEmail: alice@example.com"
    assert extract_name(text) == "Alice Johnson"

def test_extract_experience_years():
    text = "Experienced Python Engineer (2020 - 2024) and React Developer (2018 to 2020)"
    years = extract_experience_years(text)
    assert years == 6.0
