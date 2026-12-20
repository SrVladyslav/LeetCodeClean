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

**Push code** in a lazy manner

```sh
# The commit message should not be empty
./git_push.sh ""
```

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

The text after each tag replaces what is in that column. Without a tag, the column keeps whatever you typed. For a problem that is not listed, add its row first (leave the Nº cell empty: the script numbers the rows, 1 to n across all the tables).

## Easy

| Nº | Done | Exercise                                                                                                                | Data Structure                                      | Approach                                                                                                                                                                                                                                                                                                                                                                                                                      | Solution                                                                      |
| ---- | ---- | ----------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------- |
| 1 | ✅ | [Two Sum](https://leetcode.com/problems/two-sum/) | Arrays with pointers | Sort the array to order the elements, then we can easily apply the two pointers approach to find the solution in n time + the order. | [two_sum.py](easy/two_sum.py) |
| 2 | ✅ | [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) | Stack to match pairs and dict to find the opposite, | We use a dictionary with closed to open keys, this way if closed is comming, we know that is valid is a opening is in the stack, otherwise is not following the rules. | [valid_parentheses.py](easy/valid_parentheses.py) |
| 3 | ✅ | [Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/) | Just Pointers on ListNode and a temporal one | Create a temporal Node, and then while looping over the other ones, just append the smaller from both of them, append until we have no more nodes left. Finally, return the tmp_node.next to return the first pointer from starting point since when finished, we will have the pointers on the rear end. Basically the idea is to have a temporal node where we append the other stuff from. | [merge_two_sorted_lists.py](easy/merge_two_sorted_lists.py) |
| 4 | ✅ | [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | Monotonic stack. | The first approach is an ascendent monotonic stack, since we want to get ascending prices so to get more profit. The main approach is to build the stack and calculate the profit from the first and las elements of the stack, since all are ordered. The other approach is just to try mimic this with variables, but this requires to see that this is possible. Remember the idea of monotonick stack in order to use it. | [best_time_to_buy_and_sell_stock.py](easy/best_time_to_buy_and_sell_stock.py) |
| 5 | ✅ | [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) | Two pointers from opposite ends on given array | Preprocess the data to delete all the stuff, and then use the two pointers from both sides in order to compare if the letters are not different. Check the <=, since is is odd, they should compare the orverlapping values too. | [valid_palindrome.py](easy/valid_palindrome.py) |
| 6 | ✅ | [Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/) | Stack (iterative DFS) + Binary Tree | We start with the first node, then iterrate over the other, in each node we swap the children exactly once, this way we mirror them. Finally we add the children to the stack in pre-order format, so we can process them too. | [invert_binary_tree.py](easy/invert_binary_tree.py) |
| 7 | ✅ | [Valid Anagram](https://leetcode.com/problems/valid-anagram/) | Dictionary as a counter (defaultdict) | Just count the letters from one word and then remove them from the other, if there is a missmatch between counters, then is False, otherwise True. | [valid_anagram.py](easy/valid_anagram.py) |
| 8 | ✅ | [Binary Search](https://leetcode.com/problems/binary-search/) | Pointers on in-place array | The array is ordered, so use two pointers from opposite sides and the target to search the value decreasing the search space by half on each iteration. Basically if the mid pointer is the value, then return it, if not, check if the target is left or right of the middle pointer num and then move there the new respective start or end, remember to add or rest +-1. Less or equal is used to not miss some specific point. | [binary_search.py](easy/binary_search.py) |
| 9 | | [Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/) | | | |
| 10 | | [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) | | | |
| 11 | | [Single Number](https://leetcode.com/problems/single-number/) | | | |
| 12 | | [Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/) | | | |
| 13 | | [Majority Element](https://leetcode.com/problems/majority-element/) | | | |
| 14 | | [Missing Number](https://leetcode.com/problems/missing-number/) | | | |
| 15 | | [Reverse String](https://leetcode.com/problems/reverse-string/) | | | |
| 16 | | [Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/) | | | |
| 17 | | [Middle of the Linked List](https://leetcode.com/problems/middle-of-the-linked-list/) | | | |
| 18 | | [Convert Sorted Array to Binary Search Tree](https://leetcode.com/problems/convert-sorted-array-to-binary-search-tree/) | | | |
| 19 | | [Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) | | | |
| 20 | | [Symmetric Tree](https://leetcode.com/problems/symmetric-tree/) | | | |
| 21 | | [Number of 1 Bits](https://leetcode.com/problems/number-of-1-bits/) | | | |
| 22 | | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | | | |
| 23 | | [Merge Sorted Array](https://leetcode.com/problems/merge-sorted-array/) | | | |
| 24 | | [Remove Element](https://leetcode.com/problems/remove-element/) | | | |
| 25 | | [Palindrome Number](https://leetcode.com/problems/palindrome-number/) | | | |
| 26 | | [Plus One](https://leetcode.com/problems/plus-one/) | | | |
| 27 | | [Sqrt(x)](https://leetcode.com/problems/sqrtx/) | | | |
| 28 | | [Path Sum](https://leetcode.com/problems/path-sum/) | | | |
| 29 | | [Minimum Absolute Difference in BST](https://leetcode.com/problems/minimum-absolute-difference-in-bst/) | | | |
| 30 | | [Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/) | | | |

## Medium

| Nº | Done | Exercise                                                                                                                                                | Data Structure | Approach | Solution |
| ---- | ---- | ------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------- | -------- | -------- |
| 31 | | [Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) | | | |
| 32 | | [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) | | | |
| 33 | | [Best Time to Buy and Sell Stock II](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/) | | | |
| 34 | | [House Robber](https://leetcode.com/problems/house-robber/) | | | |
| 35 | | [Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/) | | | |
| 36 | | [Min Stack](https://leetcode.com/problems/min-stack/) | | | |
| 37 | | [Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/) | | | |
| 38 | | [Merge Intervals](https://leetcode.com/problems/merge-intervals/) | | | |
| 39 | | [Set Matrix Zeroes](https://leetcode.com/problems/set-matrix-zeroes/) | | | |
| 40 | | [Spiral Matrix](https://leetcode.com/problems/spiral-matrix/) | | | |
| 41 | | [3Sum](https://leetcode.com/problems/3sum/) | | | |
| 42 | | [Binary Tree Zigzag Level Order Traversal](https://leetcode.com/problems/binary-tree-zigzag-level-order-traversal/) | | | |
| 43 | | [Construct Binary Tree from Preorder and Inorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/) | | | |
| 44 | | [Container With Most Water](https://leetcode.com/problems/container-with-most-water/) | | | |
| 45 | | [Flatten Binary Tree to Linked List](https://leetcode.com/problems/flatten-binary-tree-to-linked-list/) | | | |
| 46 | | [Group Anagrams](https://leetcode.com/problems/group-anagrams/) | | | |
| 47 | | [Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/) | | | |
| 48 | | [Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) | | | |
| 49 | | [Longest Palindromic Substring](https://leetcode.com/problems/longest-palindromic-substring/) | | | |
| 50 | | [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | | | |
| 51 | | [Maximal Square](https://leetcode.com/problems/maximal-square/) | | | |
| 52 | | [Maximum Product Subarray](https://leetcode.com/problems/maximum-product-subarray/) | | | |
| 53 | | [Number of Islands](https://leetcode.com/problems/number-of-islands/) | | | |
| 54 | | [Permutations](https://leetcode.com/problems/permutations/) | | | |
| 55 | | [Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) | | | |
| 56 | | [Rotate Image](https://leetcode.com/problems/rotate-image/) | | | |
| 57 | | [Search a 2D Matrix](https://leetcode.com/problems/search-a-2d-matrix/) | | | |
| 58 | | [Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/) | | | |
| 59 | | [Subsets](https://leetcode.com/problems/subsets/) | | | |
| 60 | | [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | | | |
| 61 | | [Two Sum II - Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) | | | |
| 62 | | [Unique Paths](https://leetcode.com/problems/unique-paths/) | | | |
| 63 | | [Valid Sudoku](https://leetcode.com/problems/valid-sudoku/) | | | |
| 64 | | [Word Break](https://leetcode.com/problems/word-break/) | | | |
| 65 | | [Word Search](https://leetcode.com/problems/word-search/) | | | |
| 66 | | [Add Two Numbers](https://leetcode.com/problems/add-two-numbers/) | | | |
| 67 | | [Coin Change](https://leetcode.com/problems/coin-change/) | | | |
| 68 | | [Combination Sum](https://leetcode.com/problems/combination-sum/) | | | |
| 69 | | [Copy List with Random Pointer](https://leetcode.com/problems/copy-list-with-random-pointer/) | | | |
| 70 | | [Course Schedule](https://leetcode.com/problems/course-schedule/) | | | |
| 71 | | [Design Add and Search Words Data Structure](https://leetcode.com/problems/design-add-and-search-words-data-structure/) | | | |
| 72 | | [Game of Life](https://leetcode.com/problems/game-of-life/) | | | |
| 73 | | [Jump Game](https://leetcode.com/problems/jump-game/) | | | |
| 74 | | [Letter Combinations of a Phone Number](https://leetcode.com/problems/letter-combinations-of-a-phone-number/) | | | |
| 75 | | [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | | | |
| 76 | | [Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/) | | | |
| 77 | | [Minimum Path Sum](https://leetcode.com/problems/minimum-path-sum/) | | | |
| 78 | | [Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) | | | |
| 79 | | [Rotate Array](https://leetcode.com/problems/rotate-array/) | | | |
| 80 | | [Bitwise AND of Numbers Range](https://leetcode.com/problems/bitwise-and-of-numbers-range/) | | | |
| 81 | | [Pow(x, n)](https://leetcode.com/problems/powx-n/) | | | |
| 82 | | [Construct Binary Tree from Inorder and Postorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-inorder-and-postorder-traversal/) | | | |
| 83 | | [Binary Tree Right Side View](https://leetcode.com/problems/binary-tree-right-side-view/) | | | |
| 84 | | [Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/) | | | |
| 85 | | [Surrounded Regions](https://leetcode.com/problems/surrounded-regions/) | | | |
| 86 | | [Clone Graph](https://leetcode.com/problems/clone-graph/) | | | |
| 87 | | [Evaluate Division](https://leetcode.com/problems/evaluate-division/) | | | |
| 88 | | [Generate Parentheses](https://leetcode.com/problems/generate-parentheses/) | | | |
| 89 | | [Sort List](https://leetcode.com/problems/sort-list/) | | | |
| 90 | | [Maximum Sum Circular Subarray](https://leetcode.com/problems/maximum-sum-circular-subarray/) | | | |
| 91 | | [Find Peak Element](https://leetcode.com/problems/find-peak-element/) | | | |
| 92 | | [Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/) | | | |

## Hard

| Nº | Done | Exercise                                                                                    | Data Structure | Approach | Solution |
| ---- | ---- | ------------------------------------------------------------------------------------------- | -------------- | -------- | -------- |
| 93 | | [Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/) | | | |
| 94 | | [Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) | | | |
| 95 | | [Basic Calculator](https://leetcode.com/problems/basic-calculator/) | | | |
| 96 | | [Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/) | | | |
| 97 | | [Median of Two Sorted Arrays](https://leetcode.com/problems/median-of-two-sorted-arrays/) | | | |
| 98 | | [Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/) | | | |
| 99 | | [Word Search II](https://leetcode.com/problems/word-search-ii/) | | | |
| 100 | | [Reverse Nodes in k-Group](https://leetcode.com/problems/reverse-nodes-in-k-group/) | | | |
