def validate_generated_project(project: dict):

    required_sections = ["frontend", "backend", "docker"]

    for section in required_sections:
        if section not in project:
            raise ValueError(f"Missing section: {section}")

        if "files" not in project[section]:
            raise ValueError(f"Missing files in section: {section}")

    return True