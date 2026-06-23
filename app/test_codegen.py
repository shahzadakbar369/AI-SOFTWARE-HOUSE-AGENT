from app.agents.code_generator import CodeGeneratorAgent

agent = CodeGeneratorAgent()

architecture = {
    "system_overview": "Simple Todo App",
    "tech_stack": {
        "frontend": "React",
        "backend": "Node.js",
        "database": "MongoDB"
    }
}

result = agent.generate(
    architecture=architecture,
    project_name="Simple Todo App"
)

print(result)