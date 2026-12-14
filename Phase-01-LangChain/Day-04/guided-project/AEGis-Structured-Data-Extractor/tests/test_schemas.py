import pytest
from pydantic import ValidationError

from schemas import CandidateProfile

def test_valid_candidate():
    candidate = CandidateProfile(
        name="Rahul sharma",
        profession="Data Analyst",
        experience_years=2,
        skills=["Python,SQL"],
        expected_salary_lpa=6
    )

    assert candidate.name == "Rahul sharma"
    assert candidate.experience_years == 2

def test_negative_experience():
    with pytest.raises(ValidationError):
        CandidateProfile(
            name="Rahul",
            profession="Developer",
            experience_years=-2,
            skills=['Python'],
            expected_salary_lpa=5
        )

def test_negative_salary():
    with pytest.raises(ValidationError):
        CandidateProfile(
            name="Rahul",
            profession="Developer",
            experience_years=2,
            skills=['Python'],
            expected_salary_lpa=-5
        )

def test_missing_name():
    with pytest.raises(ValidationError):
        CandidateProfile(
            profession="Developer",
            experience_years=2,
            skills=['Python'],
            expected_salary_lpa=5
        )