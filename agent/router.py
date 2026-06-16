class Router:

    def route(
            self,
            query: str
    ):

        q = query.lower()

        if any(
                x in q
                for x in [
                    "test",
                    "pytest",
                    "unit test"
                ]
        ):
            return "test"

        if any(
                x in q
                for x in [
                    "bug",
                    "fix",
                    "error"
                ]
        ):
            return "bug"

        if any(
                x in q
                for x in [
                    "search",
                    "find",
                    "where"
                ]
        ):
            return "search"

        if any(
                x in q
                for x in [
                    "repository",
                    "repo",
                    "flow",
                    "architecture"
                ]
        ):
            return "repo_qa"

        if any(
                x in q
                for x in [
                    "ast",
                    "function",
                    "class"
                ]
        ):
            return "ast"

        return "explain"
