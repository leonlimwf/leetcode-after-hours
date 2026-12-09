# 1572. Matrix Diagonal Sum

Easy · Array / Matrix

[Original problem](https://leetcode.com/problems/matrix-diagonal-sum/) · Confirmed Accepted: 2026-12-09

[Python solution](solution.py)

Code is copied from my practice journal; it may include ChatGPT assistance. LeetCode supplies the node types and submission environment.

## Complexity Analysis

Time complexity: O(n), where n is the number of rows in the n by n matrix.

Auxiliary space complexity: O(1).

Why: One loop iteration handles both diagonals for a row. The center is subtracted once for odd n, and the code uses only scalar variables.
