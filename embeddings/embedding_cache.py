import hashlib


class EmbeddingCache:

    def __init__(self):

        self.cache = {}

    def _key(
        self,
        text: str
    ):

        return hashlib.md5(
            text.encode()
        ).hexdigest()

    def get(
        self,
        text: str
    ):

        return self.cache.get(
            self._key(text)
        )

    def set(
        self,
        text: str,
        vector
    ):

        self.cache[
            self._key(text)
        ] = vector