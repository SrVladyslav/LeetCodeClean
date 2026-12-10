"""
[DATA STRUCTURE]: Just Pointers on ListNode and a temporal one

[APPROACH]: Create a temporal Node, and then while looping over the other ones, just append the smaller from both of them,
append until we have no more nodes left. Finally, return the tmp_node.next to return the first pointer from starting point
since when finished, we will have the pointers on the rear end. Basically the idea is to have a
temporal node where we append the other stuff from.

[TEXT]: Merge Two Sorted Lists: You are given the heads of two sorted linked lists list1 and list2.
Merge the two lists into one sorted list. The merged list must contain all the original nodes, with their links rearranged so that the values are in non-decreasing order.
Return the head of the merged linked list.

Input: list1 = [1,2,4], list2 = [1,3,4]
Output: [1,1,2,3,4,4]
"""

from helpers.linked_lists import to_linked_list


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def merge_two_lists(list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
    tmp_node = ListNode()

    pointer = tmp_node
    ptr1 = list1
    ptr2 = list2

    while ptr1 or ptr2:  # While the lists exist

        if not ptr2 or (ptr1 and ptr1.val <= ptr2.val):
            pointer.next = ptr1
            ptr1 = ptr1.next  # Update the current ptr1

        else:
            pointer.next = ptr2
            ptr2 = ptr2.next

        pointer = pointer.next  # Update the current pointer

    return tmp_node.next


assert merge_two_lists(
    list1=to_linked_list([]), list2=to_linked_list([1])
).to_list() == [1]
assert merge_two_lists(
    list1=to_linked_list([1, 2, 4]), list2=to_linked_list([1, 3, 4])
).to_list() == [1, 1, 2, 3, 4, 4]
print(merge_two_lists(list1=to_linked_list([]), list2=to_linked_list([])))
assert merge_two_lists(list1=to_linked_list([]), list2=to_linked_list([])) == None
print("TESTS PASSED!")
