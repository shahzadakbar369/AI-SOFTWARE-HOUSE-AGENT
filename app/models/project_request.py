from pydantic import BaseModel
from typing import Optional, Dict, Any


class ProjectRequest(BaseModel):
    idea: Optional[str] = None
    business_analysis: Optional[Dict[str, Any]] = None