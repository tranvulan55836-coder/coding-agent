from rag.models import (
    RetrievedDocument
)

from vectordb.retriever import (
    VectorRetriever
)


class CodeRetriever:

    def __init__(self):

        self.retriever = (
            VectorRetriever()
        )

    def retrieve(
        self,
        query: str,
        top_k: int = 5
    ):

        result = (
            self.retriever.search(
                query,
                top_k
            )
        )

        docs = []

        ids = result.get(
            "ids",
            [[]]
        )[0]

        documents = result.get(
            "documents",
            [[]]
        )[0]

        metadatas = result.get(
            "metadatas",
            [[]]
        )[0]

        distances = result.get(
            "distances",
            [[]]
        )[0]

        for i in range(
            len(documents)
        ):

            docs.append(
                RetrievedDocument(
                    file_path=metadatas[i].get(
                        "path",
                        ""
                    ),
                    content=documents[i],
                    score=1 - distances[i]
                )
            )

        return docs