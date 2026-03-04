from pathlib import Path

from core.utils.default_day import BaseDay
from core.utils.linked_list import Circular_Linked_List


class Day(BaseDay):
    def __init__(self):
        self.dial: Circular_Linked_List[int] = Circular_Linked_List()
        for x in range(99):
            self.dial.append(x)

    def test(self) -> str:
        return self.impl(Path())

    def run(self) -> str:
        return f"woop {self.impl(Path())}"

    def impl(self, data_path: Path) -> str:
        return "woop"
