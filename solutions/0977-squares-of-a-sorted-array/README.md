# 977. Squares of a Sorted Array

Easy · Array / Two Pointers / Sorting

[Original problem](https://leetcode.com/problems/squares-of-a-sorted-array/) · Confirmed Accepted: 2026-12-08

[Python solution](solution.py)

Code is copied from my practice journal; it may include ChatGPT assistance. LeetCode supplies the node types and submission environment.

## Complexity Analysis

Time complexity: O(n).

Auxiliary space: O(n) for the temporary res list.

Output space: O(n) for the returned reversed slice; both lists coexist while the slice is created.

Why: The two-pointer loop processes each value once. The final slice copies all n results.
