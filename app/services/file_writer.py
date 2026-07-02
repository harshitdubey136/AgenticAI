import os


class FileWriter:

    def write(self, project_name: str, files: list):

        root = os.path.join("generated-projects", project_name)

        os.makedirs(root, exist_ok=True)

        for file in files:

            file_path = os.path.join(root, file["path"])

            os.makedirs(
                os.path.dirname(file_path),
                exist_ok=True
            )

            with open(file_path, "w", encoding="utf-8") as f:
                f.write(file["content"])

        return root