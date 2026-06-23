from app.agents.software_architect import SoftwareArchitectAgent

agent = SoftwareArchitectAgent()

dummy_business = {
    "project_name": "Test Shop",
    "functional_requirements": ["login", "cart"]
}

result = agent.design(dummy_business)

print(result)