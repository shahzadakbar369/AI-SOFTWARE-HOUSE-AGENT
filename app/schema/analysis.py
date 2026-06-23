from pydantic import BaseModel
from typing import List, Dict, Any


class BusinessAnalysis(BaseModel):
    project_name: str
    project_summary: str
    target_users: str
    functional_requirements: List[str]
    non_functional_requirements: List[str]
    features: List[str]


class Architecture(BaseModel):
    system_overview: str
    architecture_style: str
    tech_stack: Dict[str, str]
    database_design: List[Dict[str, Any]]
    api_design: List[Dict[str, Any]]
    folder_structure: List[Dict[str, Any]]
    key_components: List[str]


class ProjectPlan(BaseModel):
    estimated_duration: str
    phases: List[Dict[str, str]]
    milestones: List[str]
    team_roles: List[str]


class CostEstimate(BaseModel):
    project_complexity: str
    estimated_hours: int
    estimated_cost_usd: int
    team_breakdown: List[Dict[str, Any]]
    risk_factors: List[str]


class AnalysisResponse(BaseModel):
    business_analysis: BusinessAnalysis
    software_architecture: Architecture
    project_plan: ProjectPlan
    cost_estimation: CostEstimate