from app.agents.code_generator import CodeGeneratorAgent
from app.services.file_writer import FileWriter

# 1. create agents
codegen = CodeGeneratorAgent()
writer = FileWriter()

# 2. fake architecture input (for testing)
architecture = {
    "system_overview": "Todo App",
    "tech_stack": {
        "frontend": "React",
        "backend": "Node.js",
        "database": "MongoDB"
    }
}

# 3. generate code
generated_code = codegen.generate(
    architecture=architecture,
    project_name="TodoApp"
)

# 4. write files
project_path = writer.write_project(
    "TodoApp",
    generated_code
)

print("Project created at:", project_path)