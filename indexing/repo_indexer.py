from indexing.models import (
    FileRecord,
    RepositoryIndex
)

from indexing.file_loader import (
    FileLoader
)

from indexing.symbol_indexer import (
    SymbolIndexer
)


class RepoIndexer:

    def __init__(self):

        self.loader = FileLoader()

        self.symbol_indexer = (
            SymbolIndexer()
        )

    def build(
        self,
        repo_path: str
    ):

        files = []

        repo_files = (
            self.loader
            .load_repository(
                repo_path
            )
        )

        for item in repo_files:

            symbols = (
                self.symbol_indexer
                .index_file(
                    item["path"],
                    item["content"]
                )
            )

            record = FileRecord(
                path=item["path"],
                language="python",
                content=item["content"],
                symbols=symbols
            )

            files.append(record)

        return RepositoryIndex(
            files=files
        )