class CitationBuilder:

    def build(
        self,
        documents
    ):

        citations = []

        for doc in documents:

            citations.append(
                doc.file_path
            )

        return list(
            set(citations)
        )