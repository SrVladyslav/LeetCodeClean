"""
[DATA STRUCTURE]: Array + XOR

[APPROACH]: XOR (^) is a bit operator that return 1 when the bits are different and 0 where they are the same,
Also it follows commutative a^b = b^a and associative (a^b)^c = a^(b^c) property, meaning that we
can run over the examples and all the repeted number will cancel with 0 between them, leaving only the
not reapeated one. so we just need to perform the xor operation all over the array. Therefore we
are only using constant space memory for the xor operation, while reusing the array while running over it.

[TEXT]: Given a non-empty array of integers nums, every element appears twice except for one. Find that single one.
You must implement a solution with a linear runtime complexity and use only constant extra space.

Example 1:
Input: nums = [2,2,1]
Output: 1

Example 2:
Input: nums = [4,1,2,1,2]
Output: 4

Example 3:
Input: nums = [1]
Output: 1
"""


def single_number(nums: list[int]) -> int:
    curr_xor = None

    for num in nums:
        if curr_xor is None:
            curr_xor = num

        else:
            curr_xor ^= num

    return curr_xor  # Only the not reapeated and therefore cancelled number, will be returned
