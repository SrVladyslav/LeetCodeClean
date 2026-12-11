"""
[DATA STRUCTURE]: Stack (iterative DFS) + Binary Tree

[APPROACH]: We start with the first node, then iterrate over the other, in each node
we swap the children exactly once, this way we mirror them. Finally we add the children to
the stack in pre-order format, so we can process them too.

[TEXT]: Given the root of a binary tree, invert the tree, and return its root.
Input: root = [4,2,7,1,3,6,9]
Output: [4,7,2,9,6,3,1]
"""

from helpers.trees import TreeNode, to_tree_node


def invert_tree(root: TreeNode | None) -> TreeNode | None:
    if root is None:
        return root

    stack = [root]

    while stack:
        node = stack.pop()
        node.left, node.right = node.right, node.left

        if node.left:
            stack.append(node.left)

        if node.right:
            stack.append(node.right)

    return root


assert invert_tree(to_tree_node([4, 2, 7, 1, 3, 6, 9])) == to_tree_node(
    [4, 7, 2, 9, 6, 3, 1]
)
assert invert_tree(to_tree_node([2, 1, 3])) == to_tree_node([2, 3, 1])
assert invert_tree(to_tree_node([])) == to_tree_node([])
print("TESTS PASSED!")
