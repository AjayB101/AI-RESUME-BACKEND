from pydantic import BaseModel
from typing import List


class Experience(BaseModel):
    company: str
    role: str
    duration: str
    bullets: List[str]


class Project(BaseModel):
    name: str
    description: str


class Education(BaseModel):
    college: str
    degree: str
    year: str


class Resume(BaseModel):
    name: str
    title: str
    professional_summary: str
    skills: List[str]
    experience: List[Experience]
    projects: List[Project]
    education: List[Education]


class TailoredResumeResponse(BaseModel):
    updated_resume: Resume
