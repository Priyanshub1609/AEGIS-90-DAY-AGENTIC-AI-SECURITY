
from pydantic import BaseModel, Field


class JobCandidate(BaseModel):

    name: str = Field(
        description="Name of the candidate"
    )

    email: str | None = Field(
        default=None,
        description="Email address of the candidate"
    )

    phone: str | None = Field(
        default=None,
        description="Phone number of the candidate"
    )

    skills: list[str] = Field(
        default_factory=list,
        description="Skills of the candidate"
    )

    experience_years: int | None = Field(
        default=None,
        ge=0,
        description="Years of professional experience"
    )

    education: str | None = Field(
        default=None,
        description="Educational qualification of the candidate"
    )

    profession: str | None = Field(
        default=None,
        description="Profession of the candidate"
    )



# Adding Temporary test
if __name__ == "__main__":
    print(JobCandidate.model_json_schema())
