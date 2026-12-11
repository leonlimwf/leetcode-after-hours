# 88. Merge Sorted Array

Easy · Array / Two Pointers / Sorting

[Original problem](https://leetcode.com/problems/merge-sorted-array/) · Confirmed Accepted: 2026-12-10

[Python solution](solution.py)

Code is copied from my practice journal; it may include ChatGPT assistance. LeetCode supplies the node types and submission environment.

## Complexity Analysis

Time complexity: O(m + n).

Auxiliary space: O(1).

Why: The two pointers move only left. Each loop iteration moves at least one pointer and writes one value, for at most m + n iterations; the merge writes into nums1 and stores only three indices.
