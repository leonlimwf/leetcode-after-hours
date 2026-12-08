# 832. Flipping an Image

Easy · Array / Two Pointers / Bit Manipulation / Matrix / Simulation

[Original problem](https://leetcode.com/problems/flipping-an-image/) · Confirmed Accepted: 2026-12-09

[Python solution](solution.py)

Code is copied from my practice journal; it may include ChatGPT assistance. LeetCode supplies the node types and submission environment.

## Complexity Analysis

Time complexity: O(n^2) for an n x n matrix.

Auxiliary space: O(1).

Why: The outer loop visits n rows, and each inner loop handles about n/2 pairs plus at most one center cell. The matrix is modified in place.
