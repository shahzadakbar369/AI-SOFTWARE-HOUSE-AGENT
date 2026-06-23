from app.agents.base_agent import BaseAgent
from app.utils.json_parser import extract_json
from app.models.business_analysis import BusinessAnalysis


class BusinessAnalystAgent(BaseAgent):

    def analyze(self, project_idea: str):

        prompt = f"""
You are a Senior Business Analyst in a software company.

STRICT RULES:
- Return ONLY valid JSON
- No explanations
- No markdown
- No text outside JSON

Schema:
{{
    "project_name": "",
    "project_summary": "",
    "target_users": "",
    "functional_requirements": [],
    "non_functional_requirements": [],
    "features": []
}}

Project Idea:
{project_idea}
"""

        last_error = None

        # 🔁 Retry loop (production pattern)
        for attempt in range(3):

            try:
                response = self.llm.generate(prompt)

                data = extract_json(response)

                # Validate using Pydantic
                validated = BusinessAnalysis(**data)

                return validated.model_dump()

            except Exception as e:
                last_error = str(e)

                # Improve prompt for retry
                prompt += f"\n\nFix previous error: {last_error}"

        raise Exception(f"Agent failed after retries: {last_error}")