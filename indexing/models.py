from dataclasses import dataclass, field
from typing import List


@dataclass
class SymbolRecord:

    name: str

    symbol_type: str

    file_path: str

    start_line: int

    end_line: int


@dataclass
class FileRecord:

    path: str

    language: str

    content: str

    symbols: List[SymbolRecord] = field(
        default_factory=list
    )


@dataclass
class RepositoryIndex:

    files: List[FileRecord]