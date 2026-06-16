from agent.graph import (
    coding_graph
)

result = (
    coding_graph.invoke(
        {
            "query":
            "find bug",

            "payload":
            """
            def divide(a,b):
                return a/b
            """
        }
    )
)

print(
    result["answer"]
)