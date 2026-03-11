from pathlib import Path

from core.utils.default_day import BaseDay
from core.utils.linked_list import Circular_Linked_List, Node

TEST_DATA = "core/day1/data/test"
TEST_ANSWER = "core/day1/data/test-answer"
DATA = "core/day1/data/data"


class Day(BaseDay):
    def __init__(self):
        self.dial: Circular_Linked_List[int] = Circular_Linked_List()
        for x in range(99):
            self.dial.append(x)
        super().__init__()

    def test(self) -> str:
        answer = self.parser.read_file(Path(TEST_ANSWER)).get_str_data
        if answer == self.impl(Path(TEST_DATA)):
            return "success!"
        return "failure!"

    def run(self) -> str:
        return f"woop {self.impl(Path(DATA))}"

    def impl(self, data_path: Path) -> str:
        def left(node: Node[int]) -> Node[int]:
            assert node.prev is not None
            return node.prev

        def right(node: Node[int]) -> Node[int]:
            assert node.next is not None
            return node.next

        fn = right
        values: dict[int, int] = {}
        assert self.dial.head is not None
        current: Node[int] = self.dial.head
        for action in self.parser.read_file_lines(data_path).get_str_lines_data():
            if len(action) < 2:
                break
            direction = action[0]
            count = int(action.strip()[1:])
            if direction == "L":
                fn = left
            else:
                fn = right
            for _ in range(count):
                current = fn(current)
            if current.value in values:
                values[current.value] += 1
            else:
                values[current.value] = 1
        print(values)
        return str(values[0])
