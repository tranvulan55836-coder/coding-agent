from rag.code_summarizer import (
    CodeSummarizer
)


class SummaryIndexer:

    def __init__(self):

        self.summarizer = (
            CodeSummarizer()
        )

    def build(
        self,
        repo_index
    ):

        summaries = {}

        for file in repo_index.files:

            summaries[
                file.path
            ] = (
                self.summarizer
                .summarize(
                    file.content[:4000]
                )
            )

        return summaries