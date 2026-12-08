"""
[DATA STRUCTURE]: Arrays with pointers

[APPROACH]: Sort the array to order the elements, then we can easily apply the two pointers approach to find the solution in n time + the order.

[TEXT]: You are given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.
You may assume that each input would have exactly one solution, and you may not use the same element twice.
You can return the answer in any order.

Example 1:
Input: nums = [2,7,11,15], target = 9
Output: [0,1]
"""


def two_sum(nums: list[int], target: int) -> list[int]:
    # Constraints
    if not (2 <= len(nums) <= 20**4):
        return [-1, -1]

    # We have the solution,
    values: list[int] = [(num, idx) for idx, num in enumerate(nums)]
    values.sort()
    p1 = 0
    p2 = len(nums) - 1

    # 1 2 3 4
    # p1    p2

    while p1 < p2:
        # Base case
        sol = values[p1][0] + values[p2][0]
        if sol == target:
            return [values[p1][1], values[p2][1]]

        # what to do if the solution is not in there
        elif sol < target:
            p1 += 1

        else:
            p2 -= 1

    # don't have an actual solution
    return [-1, -1]


assert two_sum(nums=[2, 7, 11, 15], target=9) == [0, 1]
assert two_sum(nums=[3, 2, 4], target=6) == [1, 2]
assert two_sum(nums=[3, 3], target=6) == [0, 1]
assert two_sum(nums=[], target=5) == [-1, -1]
print("TESTS PASSED!")
