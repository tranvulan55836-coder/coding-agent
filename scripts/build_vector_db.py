from indexing.vector_indexer import (
    VectorIndexer
)

indexer = VectorIndexer()

indexer.build(
    "./repositories/demo_repo"
)

print(
    "Vector DB Build Success"
)