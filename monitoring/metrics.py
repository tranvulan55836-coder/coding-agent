from collections import defaultdict


class Metrics:

    def __init__(self):

        self.counter = (
            defaultdict(int)
        )

    def increment(
        self,
        metric
    ):

        self.counter[
            metric
        ] += 1

    def get_all(self):

        return dict(
            self.counter
        )


metrics = Metrics()