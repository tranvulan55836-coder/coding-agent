from embeddings.embedder import (
    Embedder
)

from vectordb.collection import (
    CodeCollection
)


class VectorRetriever:

    def __init__(self):

        self.embedder = (
            Embedder()
        )

        self.collection = (
            CodeCollection()
        )

    def search(
        self,
        query: str,
        top_k: int = 5
    ):

        embedding = (
            self.embedder.embed(
                query
            )
        )

        return (
            self.collection.query(
                embedding,
                top_k
            )
        )