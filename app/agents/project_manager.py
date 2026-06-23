from app.agents.base_agent import BaseAgent
from app.models.project_plan import ProjectPlan
from app.utils.json_parser import extract_json


class ProjectManagerAgent(BaseAgent):

    def create_plan(
        self,
        business_analysis: dict,
        software_architecture: dict
    ):

        prompt = f"""
You are a Senior IT Project Manager.

Your task is to create a complete software development plan.

Return ONLY valid JSON.

OUTPUT SCHEMA:

{{
    "estimated_duration": "string",

    "phases": [
        {{
            "name": "string",
            "duration": "string"
        }}
    ],

    "milestones": [
        "string"
    ],

    "team_roles": [
        "string"
    ]
}}

BUSINESS ANALYSIS:
{business_analysis}

SOFTWARE ARCHITECTURE:
{software_architecture}
"""

        try:

            response = self.llm.generate(prompt)

            print("PM RAW RESPONSE:", response)

            data = extract_json(response)

            print("PM PARSED JSON:", data)

            return ProjectPlan(**data).model_dump()

        except Exception as e:

            print("PM ERROR:", str(e))

            return {
                "error": str(e),
                "raw_output": response if "response" in locals() else None
            }