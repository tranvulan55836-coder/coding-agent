import chromadb

from config import (
    CHROMA_PATH
)


class ChromaManager:

    def __init__(self):

        self.client = (
            chromadb.PersistentClient(
                path=CHROMA_PATH
            )
        )

    def get_collection(
        self,
        name="codebase"
    ):

        return (
            self.client
            .get_or_create_collection(
                name=name
            )
        )