from agent.coding_agent import (
    CodingAgent
)

from rag.repo_qa import (
    RepoQA
)

from vectordb.retriever import (
    VectorRetriever
)

from indexing.vector_indexer import (
    VectorIndexer
)


agent_instance = CodingAgent()

repo_qa_instance = RepoQA()

retriever_instance = (
    VectorRetriever()
)

vector_indexer_instance = (
    VectorIndexer()
)


def get_agent():

    return agent_instance


def get_repo_qa():

    return repo_qa_instance


def get_retriever():

    return retriever_instance


def get_vector_indexer():

    return vector_indexer_instance