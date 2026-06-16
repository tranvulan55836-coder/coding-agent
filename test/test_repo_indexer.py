from indexing.repo_indexer import (
    RepoIndexer
)


def test_repo_index():

    indexer = RepoIndexer()

    index = indexer.build(
        "./repositories/demo_repo"
    )

    assert len(
        index.files
    ) > 0