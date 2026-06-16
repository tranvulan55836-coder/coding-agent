from vectordb.retriever import (
    VectorRetriever
)

retriever = (
    VectorRetriever()
)

result = retriever.search(
    "user login"
)

print(result)