from indexing.repo_indexer import (
    RepoIndexer
)

indexer = RepoIndexer()

index = indexer.build(
    "./repositories/demo_repo"
)

for file in index.files:

    print("=" * 50)

    print(file.path)

    for symbol in file.symbols:

        print(
            symbol.symbol_type,
            symbol.name
        )