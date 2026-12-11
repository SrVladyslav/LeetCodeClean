"""
[DATA STRUCTURE]: Two pointers from opposite ends on given array

[APPROACH]: Preprocess the data to delete all the stuff, and then use the two pointers from
both sides in order to compare if the letters are not different. Check the <=, since is is odd,
they should compare the orverlapping values too.

[TEXT]: A phrase is a palindrome if, after converting all uppercase letters into lowercase letters and removing all non-alphanumeric characters, it reads the same forward and backward. Alphanumeric characters include letters and numbers.
Given a string s, return true if it is a palindrome, or false otherwise.

Example 1:
Input: s = "A man, a plan, a canal: Panama"
Output: true
Explanation: "amanaplanacanalpanama" is a palindrome.
"""

import re


def is_palindrome(s: str) -> bool:
    if not (1 <= len(s) <= 2 * 10**5):
        return False

    # Preprocess the text: lowercase the s and delete all the bad chars from there
    cleaned: str = re.sub(r"[^a-z0-9]", "", s.lower())

    # Use two pointers approach, so the time and memory is O(n)
    left: int = 0
    right: int = len(cleaned) - 1

    while left <= right:
        if cleaned[left] != cleaned[right]:
            return False

        left += 1
        right -= 1

    return True


assert is_palindrome("A man, a plan, a canal: Panama") == True
assert is_palindrome(" ") == True
assert is_palindrome("race a car") == False
print("TESTS PASSED!")
