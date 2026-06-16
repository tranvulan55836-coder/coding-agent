class Planner:

    def plan(
        self,
        query: str
    ) -> str:

        q = query.lower()

        if "test" in q:
            return "test"

        if "bug" in q:
            return "bug"

        if "search" in q:
            return "search"

        return "explain"