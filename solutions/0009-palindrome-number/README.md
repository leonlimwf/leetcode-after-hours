# 9. Palindrome Number

Easy · Math

[Original problem](https://leetcode.com/problems/palindrome-number/) · Confirmed Accepted: 2026-12-22

[Python solution](solution.py)

Code is copied from my practice journal; it may include ChatGPT assistance. LeetCode supplies the node types and submission environment.

## Complexity Analysis

Time complexity: O(d), where d is the number of decimal digits (at most 10 for the 32-bit input range).

Auxiliary space: O(1).

Why: Each iteration removes one decimal digit with integer division, so the loop runs at most d times. It stores only scalar values and no growing collection.
