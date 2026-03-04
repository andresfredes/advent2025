from abc import ABC, abstractmethod
from pathlib import Path

from core.utils.parser import Parser


class BaseDay(ABC):
    def __init__(self):
        self.parser = Parser()

    @abstractmethod
    def test(self) -> str:
        pass

    @abstractmethod
    def run(self) -> str:
        pass

    @abstractmethod
    def impl(
        self,
        data_path: Path,
    ) -> str:
        pass
