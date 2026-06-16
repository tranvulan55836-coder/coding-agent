from vectordb.chroma_manager import (
    ChromaManager
)


class CodeCollection:

    def __init__(self):

        manager = ChromaManager()

        self.collection = (
            manager.get_collection()
        )

    def add(
        self,
        doc_id,
        content,
        embedding,
        metadata
    ):

        self.collection.add(
            ids=[doc_id],
            documents=[content],
            embeddings=[embedding],
            metadatas=[metadata]
        )

    def query(
        self,
        embedding,
        top_k=5
    ):

        return (
            self.collection.query(
                query_embeddings=[
                    embedding
                ],
                n_results=top_k
            )
        )