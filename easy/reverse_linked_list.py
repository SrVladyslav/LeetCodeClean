"""
[DATA STRUCTURE]: ListNode

[APPROACH]: We need to use a prev to store the other direction values
and tmp node to store the current one, while the actual current one moves to the next space.
After that, we change the directiong from the formert curr_node (tmp_node) to the previous one.
Finally we did a direction change, but we need to reset the state, so prev is temp_node again,
therefore we moved one step further while changing the direction at one node.
ATTENTION: WE SHOULD RETURN THE PREV NODE, SINDE CURR_NODE IS NONE AT THE END AND PREV IS IN HIS POSITION. I always
fuckup here, so remember that since is the main 'tricky' stuff here.

[TEXT]: Given the head of a singly linked list, reverse the list, and return the reversed list.
"""

from helpers.linked_lists import ListNode

# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


def reverse_list(head: ListNode | None = None) -> ListNode | None:
    if not head:
        return None

    curr_node = head
    prev = None  # we need a sink node for the end one

    while curr_node is not None:
        tmp_node = curr_node
        curr_node = curr_node.next
        tmp_node.next = prev  # Change the direction here
        prev = tmp_node  # Reset the loop, move one position further

    return prev  # When curr_node is None at the end, prev is in his position
