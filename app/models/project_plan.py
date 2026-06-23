from pydantic import BaseModel
from typing import List


class Phase(BaseModel):
    name: str
    duration: str


class ProjectPlan(BaseModel):
    estimated_duration: str
    phases: List[Phase]
    milestones: List[str]
    team_roles: List[str]