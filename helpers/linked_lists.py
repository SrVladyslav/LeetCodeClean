from __future__ import annotations
from typing import TypeVar

# Generic value
T = TypeVar("T")


class ListNode:
    def __init__(self, val: T = 0, next: "ListNode[T]" | None = None):
        self.val = val
        self.next = next

    def to_list(self) -> list[T]:
        tmp_list: list[T] = []
        curr_ptr = self

        while curr_ptr:
            tmp_list.append(curr_ptr.val)
            curr_ptr = curr_ptr.next

        return tmp_list


def to_linked_list(items: list[T] | None = None) -> ListNode[T] | None:
    """
    Creates a linked list from given list
    """

    tmp = ListNode()
    curr_ptr = tmp

    for item in items:
        curr_ptr.next = ListNode(val=item)
        curr_ptr = curr_ptr.next

    return tmp.next
