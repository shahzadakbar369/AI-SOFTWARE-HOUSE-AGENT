from app.agents.base_agent import BaseAgent
from app.utils.json_parser import extract_json


class CodeGeneratorAgent(BaseAgent):

    def generate(self, architecture, project_name, blueprint=None):

        output_format = """
{
  "project_structure": {
    "root": "PROJECT_NAME",
    "folders": [
      "frontend/",
      "backend/",
      "backend/routes/",
      "backend/controllers/",
      "backend/models/",
      "backend/services/",
      "config/",
      "docker/",
      "docs/"
    ]
  },
  "files": [
    {
      "path": "frontend/src/App.jsx",
      "type": "react",
      "content": "..."
    },
    {
      "path": "backend/server.js",
      "type": "express",
      "content": "..."
    },
    {
      "path": ".env.example",
      "type": "config",
      "content": "..."
    },
    {
      "path": "docker/docker-compose.yml",
      "type": "docker",
      "content": "..."
    },
    {
      "path": "README.md",
      "type": "docs",
      "content": "..."
    }
  ]
}
"""

        prompt = f"""
You are a senior software architect + principal engineer at a top tech company.

Your job is to generate a COMPLETE production-ready project scaffold.

RULES:
- Output ONLY valid JSON
- No explanations
- No markdown
- No comments outside JSON
- Must follow real-world production standards
- Must include scalable folder structure
- Must separate frontend, backend, and config properly

PROJECT NAME:
{project_name}

ARCHITECTURE:
{architecture}

BLUEPRINT:
{blueprint}

REQUIRED OUTPUT FORMAT:
{output_format}
"""

        response = self.llm.generate(prompt)
        return extract_json(response)