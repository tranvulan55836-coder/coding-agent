from collections import defaultdict


class CallGraphBuilder:

    def __init__(self):

        self.graph = defaultdict(list)

    def add_edge(
        self,
        caller,
        callee
    ):

        self.graph[
            caller
        ].append(
            callee
        )

    def get_graph(self):

        return dict(
            self.graph
        )