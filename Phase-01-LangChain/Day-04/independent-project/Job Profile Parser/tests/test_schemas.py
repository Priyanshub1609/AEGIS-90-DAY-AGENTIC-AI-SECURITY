
import sys
from pathlib import Path

import pytest
from pydantic import ValidationError

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from schemas import JobCandidate


# TEST 1: Valid candidate data
def test_valid_candidate():

    candidate = JobCandidate(
        name="Rahul Sharma",
        email="rahul@email.com",
        phone="9876543210",
        skills=["Python", "SQL", "Excel", "Power BI"],
        experience_years=2,
        education="B.Tech in Computer Science",
        profession="Data Analyst"
    )

    assert candidate.name == "Rahul Sharma"
    assert candidate.email == "rahul@email.com"
    assert candidate.experience_years == 2
    assert candidate.phone == "9876543210"
    assert len(candidate.skills) == 4


# TEST 2: Missing optional fields
def test_missing_optional_fields():

    candidate = JobCandidate(
        name="Priya Sharma"
    )

    assert candidate.name == "Priya Sharma"
    assert candidate.email is None
    assert candidate.phone is None
    assert candidate.skills == []
    assert candidate.experience_years is None
    assert candidate.education is None
    assert candidate.profession is None


# TEST 3: Negative experience rejection
def test_negative_experience():

    with pytest.raises(ValidationError):
        JobCandidate(
            name="Test Candidate",
            experience_years=-2
        )


# TEST 4: Missing required name
def test_missing_required_name():

    with pytest.raises(ValidationError):
        JobCandidate(
            email="test@email.com",
            skills=["Python"]
        )


# TEST 5: Skills default to empty list
def test_skills_default_empty_list():

    candidate = JobCandidate(
        name="Amit Kumar"
    )

    assert candidate.skills == []
    assert isinstance(candidate.skills, list)
