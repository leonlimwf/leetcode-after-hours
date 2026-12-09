# 69. Sqrt(x)

Easy · Math / Binary Search / Newton's Method

[Original problem](https://leetcode.com/problems/sqrtx/) · Confirmed Accepted: 2026-12-09

[Python solution](solution.py)

Code is copied from my practice journal; it may include ChatGPT assistance. LeetCode supplies the node types and submission environment.

## Complexity Analysis

Time complexity: O(log(x + 1)).

Auxiliary space complexity: O(1).

Why: Binary search halves the interval [0, x] each iteration and keeps only a fixed number of scalar variables.
