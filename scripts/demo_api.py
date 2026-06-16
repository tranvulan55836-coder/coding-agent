import requests


response = requests.post(
    "http://localhost:8000/api/chat",
    json={
        "query":
        "find bug",

        "payload":
        """
        def divide(a,b):
            return a/b
        """
    }
)

print(
    response.json()
)