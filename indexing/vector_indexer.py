from embeddings.embedder import (
    Embedder
)

from vectordb.collection import (
    CodeCollection
)

from indexing.repo_indexer import (
    RepoIndexer
)


class VectorIndexer:

    def __init__(self):

        self.embedder = Embedder()

        self.collection = (
            CodeCollection()
        )

        self.repo_indexer = (
            RepoIndexer()
        )

    def build(
        self,
        repo_path: str
    ):

        repo_index = (
            self.repo_indexer.build(
                repo_path
            )
        )

        counter = 0

        for file in repo_index.files:

            embedding = (
                self.embedder.embed(
                    file.content
                )
            )

            self.collection.add(
                doc_id=str(counter),
                content=file.content,
                embedding=embedding,
                metadata={
                    "path": file.path
                }
            )

            counter += 1