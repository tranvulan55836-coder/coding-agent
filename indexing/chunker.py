class CodeChunker:

    def chunk(
        self,
        code: str,
        chunk_size: int = 100
    ):

        lines = code.splitlines()

        chunks = []

        for i in range(
            0,
            len(lines),
            chunk_size
        ):

            chunk = "\n".join(
                lines[i:i+chunk_size]
            )

            chunks.append(chunk)

        return chunks