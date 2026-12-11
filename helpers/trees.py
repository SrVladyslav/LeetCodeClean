from __future__ import annotations
from collections import deque
from typing import TypeVar

T = TypeVar("T")


class TreeNode:
    def __init__(
        self,
        val: T = 0,
        left: "TreeNode" | None = None,
        right: "TreeNode" | None = None,
    ):
        self.val = val
        self.left = left
        self.right = right

    def to_list(self) -> list[T]:
        result: list[T] = []

        def _backtrack(node: TreeNode | None) -> None:
            if node is None:
                return

            # In Order (P, L, R)
            result.append(node.val)

            _backtrack(node.left)
            _backtrack(node.right)

        # Build the result array
        _backtrack(self)

        return result

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, TreeNode):
            return NotImplemented

        return (
            self.val == other.val
            and self.left == other.left
            and self.right == other.right
        )

    def __str__(self) -> str:
        return str(self.to_list())


def to_tree_node(items: list[T | None] | None = None) -> TreeNode[T] | None:
    """
    Creates a binary tree from a level-order list (LeetCode format, None = missing node)
    and returns the root.
    """
    if not items or items[0] is None:
        return None

    root = TreeNode(items[0])
    queue = deque([root])
    i = 1

    while queue and i < len(items):
        node = queue.popleft()

        if i < len(items) and items[i] is not None:
            node.left = TreeNode(items[i])
            queue.append(node.left)
        i += 1

        if i < len(items) and items[i] is not None:
            node.right = TreeNode(items[i])
            queue.append(node.right)
        i += 1

    return root
