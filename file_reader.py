import os

def read_project_files(folder_path):
    content = ""

    allowed_extensions = (
        ".py",
        ".html",
        ".css",
        ".js",
        ".java",
        ".txt",
        ".md"
    )

    for root, dirs, files in os.walk(folder_path):

        dirs[:] = [
            d for d in dirs
            if d not in ["venv", "__pycache__", ".git"]
        ]

        for file in files:

            if file.endswith(allowed_extensions):

                file_path = os.path.join(root, file)

                try:
                    with open(
                        file_path,
                        "r",
                        encoding="utf-8"
                    ) as f:

                        content += f"\n\n===== {file} =====\n"
                        content += f.read()

                except Exception:
                    continue

    return content