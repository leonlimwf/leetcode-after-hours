# 27. Remove Element

Easy · Array / Two Pointers

[Original problem](https://leetcode.com/problems/remove-element/) · Confirmed Accepted: None

[Python solution](solution.py)

Code is copied from my practice journal; it may include ChatGPT assistance. LeetCode supplies the node types and submission environment.

## Complexity Analysis

Time complexity: O(n), where n is len(nums).

Auxiliary space complexity: O(1).

Why: The loop visits each array position once and writes retained values in place. Only the indices i and k are additional state; no second array is allocated.
