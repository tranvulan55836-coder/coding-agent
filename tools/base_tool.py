from abc import ABC
from abc import abstractmethod


class BaseTool(ABC):

    name = ""

    @abstractmethod
    def run(self, *args, **kwargs):
        pass