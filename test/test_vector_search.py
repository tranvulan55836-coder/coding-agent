from vectordb.retriever import (
    VectorRetriever
)


def test_search():

    retriever = (
        VectorRetriever()
    )

    result = retriever.search(
        "login"
    )

    assert result is not None