from pydantic import BaseModel
from typing import List


class TeamBreakdown(BaseModel):
    role: str
    hours: int


class CostEstimation(BaseModel):
    project_complexity: str
    estimated_hours: int
    estimated_cost_usd: int
    team_breakdown: List[TeamBreakdown]
    risk_factors: List[str]