"""
[DATA STRUCTURE]: BFS of Binary Tree

[APPROACH]: Use an iterative BFS with deque queue to process the tree by layers, external while loop to run over all the queue elements, while you use an
internal for loop for the length of data in the queue when loop starts, therefore processing only that layer, then add to the queue the other children.
Finally, add 1 on each loop entry, since it means that we have another element at that layer.
O(N) is for time since we go over N once, and O(K) is the space, since we have one layer of nodes, at worse is N.

[TEXT]: Given the root of a binary tree, return its maximum depth.
A binary tree's maximum depth is the number of nodes along the longest path from the root node down to the farthest leaf node.

Example 1:
Input: root = [3,9,20,null,null,15,7]
Output: 3

Example 2:
Input: root = [1,null,2]
Output: 2
"""

from collections import deque

from helpers.trees import TreeNode

# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


def max_depth(root: TreeNode | None = None) -> int:
    # We can do it using DFS with tuple of node and current counting, of BFS,
    # having a common counter per layer.
    if not root:
        return 0

    # DFS
    # max_depth = 0
    # stack = [(root, 1)]
    # # Top down approach
    # while stack:
    #     curr_node, depth = stack.pop()
    #     max_depth = max(
    #         max_depth, depth
    #     )
    #     if curr_node.left is not None:
    #         stack.append((curr_node.left, depth+1))
    #     if curr_node.right is not None:
    #         stack.append((curr_node.right, depth+1))
    # return max_depth

    # BFS
    max_depth = 0
    queue = deque([root])

    while queue:
        max_depth += 1
        for _ in range(len(queue)):
            curr_node = queue.popleft()

            if curr_node.left is not None:
                queue.append(curr_node.left)

            if curr_node.right is not None:
                queue.append(curr_node.right)

    return max_depth
