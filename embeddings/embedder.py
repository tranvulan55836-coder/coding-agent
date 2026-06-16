from embeddings.codebert import (
    CodeBERTEmbedding
)

from embeddings.embedding_cache import (
    EmbeddingCache
)


class Embedder:

    def __init__(self):

        self.model = (
            CodeBERTEmbedding()
        )

        self.cache = (
            EmbeddingCache()
        )

    def embed(
        self,
        text: str
    ):

        cached = (
            self.cache.get(text)
        )

        if cached:
            return cached

        vector = (
            self.model.encode(text)
        )

        self.cache.set(
            text,
            vector
        )

        return vector