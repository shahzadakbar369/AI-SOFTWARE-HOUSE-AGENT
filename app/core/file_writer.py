import os

class FileWriter:

    def write_project(self, structure, base_path="output_project"):

        for folder, content in structure.items():
            folder_path = os.path.join(base_path, folder)
            os.makedirs(folder_path, exist_ok=True)

            for file in content.get("files", []):
                file_path = os.path.join(folder_path, file["name"])

                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(file["content"])