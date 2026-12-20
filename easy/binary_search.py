"""
[DATA STRUCTURE]: Pointers on in-place array

[APPROACH]: The array is ordered, so use two pointers from opposite sides and the target to search
the value decreasing the search space by half on each iteration. Basically if the mid pointer is the value,
then return it, if not, check if the target is left or right of the middle pointer num
and then move there the new respective start or end, remember to add or rest +-1.
Less or equal is used to not miss some specific point.

[TEXT]: Given an array of integers nums which is sorted in ascending order, and an integer target, write a function to search target in nums. If target exists, then return its index. Otherwise, return -1.
You must write an algorithm with O(log n) runtime complexity.

Example 1:
Input: nums = [-1,0,3,5,9,12], target = 9
Output: 4
Explanation: 9 exists in nums and its index is 4

Example 2:
Input: nums = [-1,0,3,5,9,12], target = 2
Output: -1
Explanation: 2 does not exist in nums so return -1
"""


def search(nums: list[int], target: int) -> int:
    start = 0
    end = len(nums) - 1

    while start <= end:
        mid = start + (end - start) // 2
        mid_num = nums[mid]

        # Base case, we found the solution
        if mid_num == target:
            return mid

        elif mid_num <= target:
            start = mid + 1
        else:
            end = mid - 1
    return -1  # Not found


assert search(nums=[-1, 0, 3, 5, 9, 12], target=9) == 4
assert search(nums=[-1, 0, 3, 5, 9, 12], target=2) == -1
print("TESTS PASSED!")
