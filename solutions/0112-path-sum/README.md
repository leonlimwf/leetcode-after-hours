# 112. Path Sum

Easy · Tree / Depth-First Search / Breadth-First Search / Binary Tree

[Original problem](https://leetcode.com/problems/path-sum/) · Confirmed Accepted: 2026-12-09

[Python solution](solution.py)

Code is copied from my practice journal; it may include ChatGPT assistance. LeetCode supplies the node types and submission environment.

## Complexity Analysis

Time complexity: O(n), where n is the number of nodes.

Auxiliary space complexity: O(h) for the recursion stack, where h is tree height; worst-case O(n).

Why: Each node is visited at most once. The recursive call stack follows a root-to-leaf path, so its depth is bounded by the tree height.
