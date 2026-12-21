# 35. Search Insert Position

Easy · Array / Binary Search

[Original problem](https://leetcode.com/problems/search-insert-position/) · Confirmed Accepted: None

[Python solution](solution.py)

Code is copied from my practice journal; it may include ChatGPT assistance. LeetCode supplies the node types and submission environment.

## Complexity Analysis

Time complexity: O(log n), where n is len(nums).

Auxiliary space complexity: O(1).

Why: Each iteration halves the remaining search interval; the code keeps only left, right, and mid.
