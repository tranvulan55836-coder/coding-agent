class ContextCompressor:

    def compress(
        self,
        docs,
        max_chars=8000
    ):

        total = 0

        result = []

        for doc in docs:

            length = len(
                doc.content
            )

            if (
                total + length
                > max_chars
            ):
                break

            result.append(
                doc
            )

            total += length

        return result