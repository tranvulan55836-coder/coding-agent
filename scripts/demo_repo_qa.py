from rag.repo_qa import (
    RepoQA
)

qa = RepoQA()

result = qa.ask(
    "How does user login work?"
)

print("\nANSWER:\n")

print(
    result.answer
)

print("\nSOURCES:\n")

for source in result.sources:

    print(source)