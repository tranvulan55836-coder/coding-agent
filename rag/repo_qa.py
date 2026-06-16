from rag.retriever import (
    CodeRetriever
)

from rag.prompt_builder import (
    PromptBuilder
)

from rag.answer_generator import (
    AnswerGenerator
)

from rag.citation import (
    CitationBuilder
)

from rag.models import (
    QAResponse
)
from rag.context_compressor import (
    ContextCompressor
)

class RepoQA:

    def __init__(self):

        self.retriever = (
            CodeRetriever()
        )

        self.prompt_builder = (
            PromptBuilder()
        )

        self.generator = (
            AnswerGenerator()
        )

        self.citation = (
            CitationBuilder()
        )
        self.compressor = (
            ContextCompressor()
        )

    def ask(
        self,
        query: str
    ):

        docs = (
            self.retriever.retrieve(
                query
            )
        )

        prompt = (
            self.prompt_builder.build(
                query,
                docs
            )
        )

        answer = (
            self.generator.generate(
                prompt
            )
        )

        sources = (
            self.citation.build(
                docs
            )
        )
        docs = (
            self.compressor.compress(
                docs
            )
        )

        return QAResponse(
            answer=answer,
            sources=sources
        )