from dataclasses import dataclass
from typing import List


@dataclass
class RetrievedDocument:

    file_path: str

    content: str

    score: float


@dataclass
class QAResponse:

    answer: str

    sources: List[str]