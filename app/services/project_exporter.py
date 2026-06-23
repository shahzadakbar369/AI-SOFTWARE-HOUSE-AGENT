import shutil
from pathlib import Path


class ProjectExporter:

    def zip_project(self, project_path: str):

        output_zip = project_path + ".zip"

        shutil.make_archive(
            project_path,
            'zip',
            project_path
        )

        return output_zip