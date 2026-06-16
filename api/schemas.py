from pydantic import BaseModel
from typing import List
from typing import Optional


class ChatRequest(BaseModel):

    query: str

    payload: str


class ChatResponse(BaseModel):

    answer: str


class SearchRequest(BaseModel):

    query: str

    top_k: int = 5


class RepoIndexRequest(BaseModel):

    repo_path: str


class RepoQARequest(BaseModel):

    query: str


class RepoQAResponse(BaseModel):

    answer: str

    sources: List[str]


class HealthResponse(BaseModel):

    status: str


class ErrorResponse(BaseModel):

    error: str