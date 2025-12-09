from pydantic import BaseModel
from typing import List, Union
from enum import Enum

class ResumeScorer(BaseModel):
    overall_score: Union[int, float]
    secure_description: str
    skills_match: dict
    experience_match: dict
    education_match: dict
    job_compliance: dict
    additional_point: List[str]
    improvement: List[str]