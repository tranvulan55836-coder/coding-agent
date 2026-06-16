from fastapi import APIRouter
from fastapi import Depends

from api.schemas import *

from api.dependencies import (
    get_agent,
    get_repo_qa,
    get_retriever,
    get_vector_indexer
)

router = APIRouter()

