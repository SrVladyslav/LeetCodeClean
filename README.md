# LeetCode Clean

My LeetCode solutions, tracked by difficulty. This repository is for learning purposes only.

**Setup** (requires [uv](https://docs.astral.sh/uv/)):

```sh
uv sync                         # create .venv and install the helpers package
uv run python easy/two_sum.py   # run a solution
```

```sh
# refresh the tables below
uv run update_readme.py
```

## Easy

| Done | Exercise                                                                                                                | Data Structure                                      | Approach                                                                                                                                                               | Solution                                          |
| ---- | ----------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------- |
| ✅   | [Two Sum](https://leetcode.com/problems/two-sum/)                                                                       | Arrays with pointers                                | Sort the array to order the elements, then we can easily apply the two pointers approach to find the solution in n time + the order.                                   | [two_sum.py](easy/two_sum.py)                     |
| ✅   | [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/)                                                   | Stack to match pairs and dict to find the opposite, | We use a dictionary with closed to open keys, this way if closed is comming, we know that is valid is a opening is in the stack, otherwise is not following the rules. | [valid_parentheses.py](easy/valid_parentheses.py) |
| ✅ | [Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/) | Just Pointers on ListNode and a temporal one | Create a temporal Node, and then while looping over the other ones, just append the smaller from both of them, append until we have no more nodes left. Finally, return the tmp_node.next to return the first pointer from starting point since when finished, we will have the pointers on the rear end. Basically the idea is to have a temporal node where we append the other stuff from. | [merge_two_sorted_lists.py](easy/merge_two_sorted_lists.py) |
|      | [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/)                       |                                                     |                                                                                                                                                                        |                                                   |
|      | [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/)                                                     |                                                     |                                                                                                                                                                        |                                                   |
|      | [Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/)                                                 |                                                     |                                                                                                                                                                        |                                                   |
|      | [Valid Anagram](https://leetcode.com/problems/valid-anagram/)                                                           |                                                     |                                                                                                                                                                        |                                                   |
|      | [Binary Search](https://leetcode.com/problems/binary-search/)                                                           |                                                     |                                                                                                                                                                        |                                                   |
|      | [Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/)                                                   |                                                     |                                                                                                                                                                        |                                                   |
|      | [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/)                             |                                                     |                                                                                                                                                                        |                                                   |
|      | [Single Number](https://leetcode.com/problems/single-number/)                                                           |                                                     |                                                                                                                                                                        |                                                   |
|      | [Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/)                                               |                                                     |                                                                                                                                                                        |                                                   |
|      | [Majority Element](https://leetcode.com/problems/majority-element/)                                                     |                                                     |                                                                                                                                                                        |                                                   |
|      | [Missing Number](https://leetcode.com/problems/missing-number/)                                                         |                                                     |                                                                                                                                                                        |                                                   |
|      | [Reverse String](https://leetcode.com/problems/reverse-string/)                                                         |                                                     |                                                                                                                                                                        |                                                   |
|      | [Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/)                                       |                                                     |                                                                                                                                                                        |                                                   |
|      | [Middle of the Linked List](https://leetcode.com/problems/middle-of-the-linked-list/)                                   |                                                     |                                                                                                                                                                        |                                                   |
|      | [Convert Sorted Array to Binary Search Tree](https://leetcode.com/problems/convert-sorted-array-to-binary-search-tree/) |                                                     |                                                                                                                                                                        |                                                   |
|      | [Climbing Stairs](https://leetcode.com/problems/climbing-stairs/)                                                       |                                                     |                                                                                                                                                                        |                                                   |
|      | [Symmetric Tree](https://leetcode.com/problems/symmetric-tree/)                                                         |                                                     |                                                                                                                                                                        |                                                   |
|      | [Number of 1 Bits](https://leetcode.com/problems/number-of-1-bits/)                                                     |                                                     |                                                                                                                                                                        |                                                   |
|      | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/)                                                 |                                                     |                                                                                                                                                                        |                                                   |
|      | [Merge Sorted Array](https://leetcode.com/problems/merge-sorted-array/)                                                 |                                                     |                                                                                                                                                                        |                                                   |
|      | [Remove Element](https://leetcode.com/problems/remove-element/)                                                         |                                                     |                                                                                                                                                                        |                                                   |
|      | [Palindrome Number](https://leetcode.com/problems/palindrome-number/)                                                   |                                                     |                                                                                                                                                                        |                                                   |
|      | [Plus One](https://leetcode.com/problems/plus-one/)                                                                     |                                                     |                                                                                                                                                                        |                                                   |
|      | [Sqrt(x)](https://leetcode.com/problems/sqrtx/)                                                                         |                                                     |                                                                                                                                                                        |                                                   |
|      | [Path Sum](https://leetcode.com/problems/path-sum/)                                                                     |                                                     |                                                                                                                                                                        |                                                   |
|      | [Minimum Absolute Difference in BST](https://leetcode.com/problems/minimum-absolute-difference-in-bst/)                 |                                                     |                                                                                                                                                                        |                                                   |
|      | [Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/)               |                                                     |                                                                                                                                                                        |                                                   |

## Medium

| Done | Exercise                                                                                                                                                | Data Structure | Approach | Solution |
| ---- | ------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------- | -------- | -------- |
|      | [Maximum Subarray](https://leetcode.com/problems/maximum-subarray/)                                                                                     |                |          |          |
|      | [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/)                                                             |                |          |          |
|      | [Best Time to Buy and Sell Stock II](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/)                                                 |                |          |          |
|      | [House Robber](https://leetcode.com/problems/house-robber/)                                                                                             |                |          |          |
|      | [Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/)                                                               |                |          |          |
|      | [Min Stack](https://leetcode.com/problems/min-stack/)                                                                                                   |                |          |          |
|      | [Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/)                                                           |                |          |          |
|      | [Merge Intervals](https://leetcode.com/problems/merge-intervals/)                                                                                       |                |          |          |
|      | [Set Matrix Zeroes](https://leetcode.com/problems/set-matrix-zeroes/)                                                                                   |                |          |          |
|      | [Spiral Matrix](https://leetcode.com/problems/spiral-matrix/)                                                                                           |                |          |          |
|      | [3Sum](https://leetcode.com/problems/3sum/)                                                                                                             |                |          |          |
|      | [Binary Tree Zigzag Level Order Traversal](https://leetcode.com/problems/binary-tree-zigzag-level-order-traversal/)                                     |                |          |          |
|      | [Construct Binary Tree from Preorder and Inorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/)   |                |          |          |
|      | [Container With Most Water](https://leetcode.com/problems/container-with-most-water/)                                                                   |                |          |          |
|      | [Flatten Binary Tree to Linked List](https://leetcode.com/problems/flatten-binary-tree-to-linked-list/)                                                 |                |          |          |
|      | [Group Anagrams](https://leetcode.com/problems/group-anagrams/)                                                                                         |                |          |          |
|      | [Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/)                                                               |                |          |          |
|      | [Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/)                                                       |                |          |          |
|      | [Longest Palindromic Substring](https://leetcode.com/problems/longest-palindromic-substring/)                                                           |                |          |          |
|      | [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/)                         |                |          |          |
|      | [Maximal Square](https://leetcode.com/problems/maximal-square/)                                                                                         |                |          |          |
|      | [Maximum Product Subarray](https://leetcode.com/problems/maximum-product-subarray/)                                                                     |                |          |          |
|      | [Number of Islands](https://leetcode.com/problems/number-of-islands/)                                                                                   |                |          |          |
|      | [Permutations](https://leetcode.com/problems/permutations/)                                                                                             |                |          |          |
|      | [Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/)                                                     |                |          |          |
|      | [Rotate Image](https://leetcode.com/problems/rotate-image/)                                                                                             |                |          |          |
|      | [Search a 2D Matrix](https://leetcode.com/problems/search-a-2d-matrix/)                                                                                 |                |          |          |
|      | [Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/)                                                         |                |          |          |
|      | [Subsets](https://leetcode.com/problems/subsets/)                                                                                                       |                |          |          |
|      | [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/)                                                                       |                |          |          |
|      | [Two Sum II - Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/)                                                   |                |          |          |
|      | [Unique Paths](https://leetcode.com/problems/unique-paths/)                                                                                             |                |          |          |
|      | [Valid Sudoku](https://leetcode.com/problems/valid-sudoku/)                                                                                             |                |          |          |
|      | [Word Break](https://leetcode.com/problems/word-break/)                                                                                                 |                |          |          |
|      | [Word Search](https://leetcode.com/problems/word-search/)                                                                                               |                |          |          |
|      | [Add Two Numbers](https://leetcode.com/problems/add-two-numbers/)                                                                                       |                |          |          |
|      | [Coin Change](https://leetcode.com/problems/coin-change/)                                                                                               |                |          |          |
|      | [Combination Sum](https://leetcode.com/problems/combination-sum/)                                                                                       |                |          |          |
|      | [Copy List with Random Pointer](https://leetcode.com/problems/copy-list-with-random-pointer/)                                                           |                |          |          |
|      | [Course Schedule](https://leetcode.com/problems/course-schedule/)                                                                                       |                |          |          |
|      | [Design Add and Search Words Data Structure](https://leetcode.com/problems/design-add-and-search-words-data-structure/)                                 |                |          |          |
|      | [Game of Life](https://leetcode.com/problems/game-of-life/)                                                                                             |                |          |          |
|      | [Jump Game](https://leetcode.com/problems/jump-game/)                                                                                                   |                |          |          |
|      | [Letter Combinations of a Phone Number](https://leetcode.com/problems/letter-combinations-of-a-phone-number/)                                           |                |          |          |
|      | [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/)                                                             |                |          |          |
|      | [Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/)                                                         |                |          |          |
|      | [Minimum Path Sum](https://leetcode.com/problems/minimum-path-sum/)                                                                                     |                |          |          |
|      | [Course Schedule II](https://leetcode.com/problems/course-schedule-ii/)                                                                                 |                |          |          |
|      | [Rotate Array](https://leetcode.com/problems/rotate-array/)                                                                                             |                |          |          |
|      | [Bitwise AND of Numbers Range](https://leetcode.com/problems/bitwise-and-of-numbers-range/)                                                             |                |          |          |
|      | [Pow(x, n)](https://leetcode.com/problems/powx-n/)                                                                                                      |                |          |          |
|      | [Construct Binary Tree from Inorder and Postorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-inorder-and-postorder-traversal/) |                |          |          |
|      | [Binary Tree Right Side View](https://leetcode.com/problems/binary-tree-right-side-view/)                                                               |                |          |          |
|      | [Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/)                                                   |                |          |          |
|      | [Surrounded Regions](https://leetcode.com/problems/surrounded-regions/)                                                                                 |                |          |          |
|      | [Clone Graph](https://leetcode.com/problems/clone-graph/)                                                                                               |                |          |          |
|      | [Evaluate Division](https://leetcode.com/problems/evaluate-division/)                                                                                   |                |          |          |
|      | [Generate Parentheses](https://leetcode.com/problems/generate-parentheses/)                                                                             |                |          |          |
|      | [Sort List](https://leetcode.com/problems/sort-list/)                                                                                                   |                |          |          |
|      | [Maximum Sum Circular Subarray](https://leetcode.com/problems/maximum-sum-circular-subarray/)                                                           |                |          |          |
|      | [Find Peak Element](https://leetcode.com/problems/find-peak-element/)                                                                                   |                |          |          |
|      | [Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/)                                             |                |          |          |

## Hard

| Done | Exercise                                                                                    | Data Structure | Approach | Solution |
| ---- | ------------------------------------------------------------------------------------------- | -------------- | -------- | -------- |
|      | [Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/)         |                |          |          |
|      | [Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/)                   |                |          |          |
|      | [Basic Calculator](https://leetcode.com/problems/basic-calculator/)                         |                |          |          |
|      | [Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/) |                |          |          |
|      | [Median of Two Sorted Arrays](https://leetcode.com/problems/median-of-two-sorted-arrays/)   |                |          |          |
|      | [Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/)                 |                |          |          |
|      | [Word Search II](https://leetcode.com/problems/word-search-ii/)                             |                |          |          |
|      | [Reverse Nodes in k-Group](https://leetcode.com/problems/reverse-nodes-in-k-group/)         |                |          |          |

## How to add a solution

1. Save the file in `easy/`, `medium/` or `hard/`. Name it after the problem's URL, with `_` instead of `-`: `/problems/group-anagrams/` becomes `medium/group_anagrams.py`.
2. Start the file with a docstring describing your solution:

   ```python
   """
   [DATA STRUCTURE]: arrays

   [APPROACH]: Sort the array, then use two pointers.

   [TEXT]:
   """
   ```

3. Run `python update_readme.py` to update the tables.
4. Commit the solution together with this README.

The text after each tag replaces what is in that column. Without a tag, the column keeps whatever you typed. For a problem that is not listed, add its row first.
