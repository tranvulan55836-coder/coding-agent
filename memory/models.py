from dataclasses import dataclass
from datetime import datetime


@dataclass
class MemoryItem:

    role: str

    content: str

    timestamp: datetime