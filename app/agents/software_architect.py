from app.agents.base_agent import BaseAgent
from app.models.software_architecture import SoftwareArchitecture
from app.utils.json_parser import extract_json


class SoftwareArchitectAgent(BaseAgent):

    def design(self, business_analysis: dict):

        prompt = f"""
You are a Senior Software Architect working in a top software company.

Your task is to design FULL system architecture from business requirements.

YOU MUST FOLLOW THIS RULE:
- Return ONLY valid JSON
- Do NOT skip any field
- Do NOT include explanations

OUTPUT SCHEMA:

{{
  "system_overview": "string",
  "architecture_style": "monolith | microservices | serverless",

  "tech_stack": {{
    "frontend": "string",
    "backend": "string",
    "database": "string",
    "auth": "string"
  }},

  "database_design": [
    {{
      "name": "table_name",
      "fields": ["field1", "field2"]
    }}
  ],

  "api_design": [
    {{
      "name": "endpoint_name",
      "method": "GET/POST/PUT/DELETE",
      "path": "/api/...",
      "description": "string"
    }}
  ],

  "folder_structure": [
    {{
      "name": "folder",
      "children": []
    }}
  ],

  "key_components": ["string"]
}}

BUSINESS INPUT:
{business_analysis}
"""

        try:
            response = self.llm.generate(prompt)

            print("ARCHITECT RAW RESPONSE:", response)

            data = extract_json(response)

            print("ARCHITECT PARSED JSON:", data)

            # 🔥 SAFE VALIDATION
            required_keys = [
                "system_overview",
                "architecture_style",
                "tech_stack",
                "database_design",
                "api_design",
                "folder_structure",
                "key_components"
            ]

            for key in required_keys:
                if key not in data:
                    data[key] = (
                        [] if key in [
                            "database_design",
                            "api_design",
                            "folder_structure",
                            "key_components"
                        ]
                        else "N/A"
                    )

            return SoftwareArchitecture(**data).model_dump()

        except Exception as e:
            print("ARCHITECT ERROR:", str(e))

            return {
                "error": str(e),
                "raw_output": response if 'response' in locals() else None
            }