from rag.repo_qa import (
    RepoQA
)


def test_repo_qa():

    qa = RepoQA()

    result = qa.ask(
        "login process"
    )

    assert result.answer

    assert isinstance(
        result.sources,
        list
    )