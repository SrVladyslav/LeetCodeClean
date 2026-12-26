"""
[DATA STRUCTURE]: Dictionary, or maths: Boyer-Moore Vote Algorithm

[APPROACH]: easiest one is to count and get the majority number, but Boyer Moore is more
interesting to remember and study since is a mathematical approach. start with the first number as
a candidate, then update the balances with +1 if numbers are the same to the candidate, or
-1 otherwise, update the candidate when balance is equal to 0, therefore the last standing number
is the one that has the majority of them.

[TEXT]: Given an array nums of size n, return the majority element.
The majority element is the element that appears more than ⌊n / 2⌋ times. You may assume that the majority element always exists in the array.

Example 1:
Input: nums = [3,2,3]
Output: 3

Example 2:
Input: nums = [2,2,1,1,1,2,2]
Output: 2
"""


def majority_element(nums: list[int]) -> int:
    # Easy approach, O(N)
    # mid = len(nums) // 2

    # for v, n in Counter(nums).items():
    #     if n > mid:
    #         return v

    # Maths Boyer Moore approach, since the text mentions M > N/2
    #
    # Boyer-Moore Vote algorithm.
    # A majority element appears M > N/2 times, so M > N - M. Removing pairs of distinct
    # elements preserves this inequality:  M - 1 > (N-M) - 1
    #
    # Each mismatch cancels one candidate ocurrence. Since the majority outnumbers all other
    # elements combined, it must survive cancellation.
    # Time: O(N) | Space O(1)

    candidate: int | None = None
    balance: int = 0

    for n in nums:
        if balance == 0:
            candidate = n

        if n == candidate:
            balance += 1
        else:
            balance -= 1

    return candidate
