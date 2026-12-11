"""
[DATA STRUCTURE]: Dictionary as a counter (defaultdict)

[APPROACH]: Just count the letters from one word and then remove them from the other,
if there is a missmatch between counters, then is False, otherwise True.

[TEXT]:Given two strings s and t, return true if t is an anagram of s, and false otherwise.

Example 1:
Input: s = "anagram", t = "nagaram"
Output: true

Example 2:
Input: s = "rat", t = "car"
Output: false

An anagram is a word or phrase formed by rearranging the letters of a different word or phrase, using all the original letters exactly once.

Follow up: What if the inputs contain Unicode characters? How would you adapt your solution to such a case?
"""

from collections import defaultdict

"""  
Follow up: Using defaultdict is better in large Unicode strs, since counter can go up to O(n^2).
for small examples, the str.count is faster because it runs directly on C. 
"""


def is_anagram(s: str, t: str) -> bool:
    counter = defaultdict(int)

    # Count the first word and second word.
    for ch in s:
        counter[ch] += 1

    for ch in t:
        counter[ch] -= 1

    # Check if the counter sumn is 0
    for val in counter.values():
        if val != 0:
            return False

    return True


assert is_anagram(s="anagram", t="nagaram") == True
assert is_anagram(s="rat", t="car") == False
assert is_anagram(s="a", t="") == False
print("TESTS PASSED!")
