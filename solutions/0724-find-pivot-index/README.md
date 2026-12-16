# 724. Find Pivot Index

Easy · Array / Prefix Sum

[Original problem](https://leetcode.com/problems/find-pivot-index/) · Confirmed Accepted: 2026-12-09

[Python solution](solution.py)

Code is copied from my practice journal; it may include ChatGPT assistance. LeetCode supplies the node types and submission environment.

## Complexity Analysis

Time complexity: O(n), where n is len(nums).

Auxiliary space complexity: O(n).

Why: The code makes two linear passes: one fills prefixSum with n + 1 values, then one checks each index. The prefixSum array uses O(n) extra space.
