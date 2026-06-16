from collections import defaultdict


class DependencyGraph:

    def __init__(self):

        self.graph = defaultdict(
            set
        )

    def add_dependency(
        self,
        source,
        target
    ):

        self.graph[
            source
        ].add(
            target
        )

    def get_dependencies(
        self,
        source
    ):

        return list(
            self.graph.get(
                source,
                []
            )
        )

    def export(self):

        return {
            k: list(v)
            for k, v
            in self.graph.items()
        }