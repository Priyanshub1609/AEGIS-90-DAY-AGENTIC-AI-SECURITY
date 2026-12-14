from pydantic import BaseModel, Field

class CandidateProfile(BaseModel):
    name : str = Field(description="Candidate's full name")

    profession: str = Field(
        description="candidate's profession role"
    )

    experience_years: int = Field(
        ge = 0,
        description="Years of professional experience"
    )

    skills: list[str] = Field(
        description="List of candidate's technical skills"

    )

    expected_salary_lpa: int = Field(
        ge=0,
        description="Expected annual salary in lakhs"
    )

if __name__=="__main__":
    print(CandidateProfile.model_json_schema())