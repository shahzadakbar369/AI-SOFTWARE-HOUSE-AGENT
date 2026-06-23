from pathlib import Path


class FileWriter:

    def write_project(self, project_name, code_output):

        root = Path("generated_projects") / project_name

        for section in code_output.values():
            for file in section.get("files", []):

                file_path = root / file["path"]
                file_path.parent.mkdir(parents=True, exist_ok=True)

                file_path.write_text(
                    file["content"],
                    encoding="utf-8"
                )

        return str(root)