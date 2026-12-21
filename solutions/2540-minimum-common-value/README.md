# 2540. Minimum Common Value

Easy · Array / Hash Table / Two Pointers / Binary Search

[Original problem](https://leetcode.com/problems/minimum-common-value/) · Confirmed Accepted: None

[Python solution](solution.py)

Code is copied from my practice journal; it may include ChatGPT assistance. LeetCode supplies the node types and submission environment.

## Complexity Analysis

Time complexity: O(m + n), where m and n are the input array lengths.

Auxiliary space complexity: O(1).

Why: The endpoint check is constant time; then each sorted-array pointer only moves forward, so each element is passed at most once.
