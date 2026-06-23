from app.agents.base_agent import BaseAgent
from app.models.cost_estimation import CostEstimation
from app.utils.json_parser import extract_json


class CostEstimatorAgent(BaseAgent):

    def estimate(
        self,
        business_analysis: dict,
        software_architecture: dict,
        project_plan: dict
    ):

        prompt = f"""
You are a Senior Software Project Cost Estimator.

Your job is to estimate effort, cost, and risks for a software project.

Return ONLY valid JSON.

STRICT OUTPUT FORMAT:

{{
  "project_complexity": "Low | Medium | High",

  "estimated_hours": number,
  "estimated_cost_usd": number,

  "team_breakdown": [
    {{
      "role": "string",
      "hours": number
    }}
  ],

  "risk_factors": [
    "string"
  ]
}}

RULES:
- No explanations
- No markdown
- Only valid JSON
- Be realistic and industry-based

INPUTS:

BUSINESS:
{business_analysis}

ARCHITECTURE:
{software_architecture}

PROJECT PLAN:
{project_plan}
"""

        try:
            response = self.llm.generate(prompt)

            print("COST ESTIMATOR RAW:", response)

            data = extract_json(response)

            print("COST ESTIMATOR PARSED:", data)

            return CostEstimation(**data).model_dump()

        except Exception as e:

            print("COST ESTIMATOR ERROR:", str(e))

            return {
                "error": str(e),
                "raw_output": response if "response" in locals() else None
            }