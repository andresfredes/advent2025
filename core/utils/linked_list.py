from typing import Generic, TypeVar

T = TypeVar("T")


class Node(Generic[T]):
    def __init__(
        self,
        value: T,
        prev: Node[T] | None = None,
        next: Node[T] | None = None,
    ):
        self.value: T = value
        self.prev: Node[T] | None = prev
        self.next: Node[T] | None = next


class Circular_Linked_List(Generic[T]):
    def __init__(self):
        self.head: Node[T] | None = None

    def append(self, value: T) -> None:
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            new_node.next = new_node
            new_node.prev = new_node
        else:
            assert self.head.prev is not None
            tail = self.head.prev
            tail.next = new_node
            new_node.prev = tail
            new_node.next = self.head
            self.head.prev = new_node


class Doubly_Linked_List(Generic[T]):
    def __init__(self):
        self.head: Node[T] | None = None
        self.tail: Node[T] | None = None

    def append(self, value: T) -> None:
        new_node = Node(value)
        if not self.head:
            self.head = new_node
            self.tail = new_node
        else:
            if self.tail:
                self.tail.next = new_node
                new_node.prev = self.tail
                self.tail = new_node

    def insert(self, value: T) -> None:
        raise NotImplementedError
