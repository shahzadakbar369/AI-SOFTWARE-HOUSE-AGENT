from pydantic import BaseModel
from typing import List, Dict, Any


class SoftwareArchitecture(BaseModel):
    system_overview: str
    architecture_style: str

    tech_stack: Dict[str, str]

    # FIX: allow structured objects, not strings
    database_design: List[Dict[str, Any]]
    api_design: List[Dict[str, Any]]
    folder_structure: List[Dict[str, Any]]

    key_components: List[str]