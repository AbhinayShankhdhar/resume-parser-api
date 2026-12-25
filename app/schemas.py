from pydantic import BaseModel


class Education(BaseModel):
    institution: str
    degree: str | None
    start_year: int | None
    end_year: int | None


class Job(BaseModel):
    company: str
    title: str
    start_date: str | None
    end_date: str | None


class Resume(BaseModel):
    name: str
    email: str | None
    skills: list[str]
    education: list[Education]
    jobs: list[Job]

