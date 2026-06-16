from pathlib import Path


SUPPORTED_EXTENSIONS = {
    ".py",
    ".js",
    ".ts",
    ".java"
}


class FileLoader:

    def load_repository(
        self,
        repo_path: str
    ):

        files = []

        for file in Path(
            repo_path
        ).rglob("*"):

            if not file.is_file():
                continue

            if file.suffix not in (
                SUPPORTED_EXTENSIONS
            ):
                continue

            try:

                content = (
                    file.read_text(
                        encoding="utf-8"
                    )
                )

                files.append(
                    {
                        "path": str(file),
                        "content": content
                    }
                )

            except Exception:

                pass

        return files