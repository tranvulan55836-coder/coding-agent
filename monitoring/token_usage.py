class TokenTracker:

    def __init__(self):

        self.total = 0

    def add(
        self,
        tokens
    ):

        self.total += tokens

    def usage(self):

        return self.total


token_tracker = (
    TokenTracker()
)