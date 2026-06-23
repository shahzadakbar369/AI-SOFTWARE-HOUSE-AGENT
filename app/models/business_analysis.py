from pydantic import BaseModel, Field
from typing import List


class BusinessAnalysis(BaseModel):
    project_name: str = Field(..., min_length=3)
    project_summary: str
    target_users: str

    functional_requirements: List[str]
    non_functional_requirements: List[str]
    features: List[str]