"""
[DATA STRUCTURE]: LinkedList

[APPROACH]: Use two pointers, one goes one step and the other two steps, so if there is
a cycle somewhere, they will collide, otherwise is they end in None, we have no cycle at all.

[TEXT]: Given head, the head of a linked list, determine if the linked list has a cycle in it.
There is a cycle in a linked list if there is some node in the list that can be reached again by continuously following the next pointer. Internally, pos is used to denote the index of the node that tail's next pointer is connected to. Note that pos is not passed as a parameter.
Return true if there is a cycle in the linked list. Otherwise, return false.

Example 1:
Input: head = [3,2,0,-4], pos = 1
Output: true
Explanation: There is a cycle in the linked list, where the tail connects to the 1st node (0-indexed).
"""

# Definition for singly-linked list.
#
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

from helpers.linked_lists import ListNode


def has_cycle(head: ListNode | None = None) -> bool:
    if not head:
        return False

    fast_ptr = head.next
    slow_ptr = head

    while slow_ptr is not None and fast_ptr is not None:
        # Base case: we found the cycle
        if fast_ptr == slow_ptr:
            return True  # Cycle in here

        slow_ptr = slow_ptr.next
        fast_ptr = fast_ptr.next.next if fast_ptr.next is not None else None

    return False
