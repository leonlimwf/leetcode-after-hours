# 202. Happy Number

Easy · Math / Hash Table / Two Pointers

[Original problem](https://leetcode.com/problems/happy-number/) · Confirmed Accepted: None

[Python solution](solution.py)

Code is copied from my practice journal; it may include ChatGPT assistance. LeetCode supplies the node types and submission environment.

## Complexity Analysis

Time complexity: O(1) under the given 32-bit integer constraint.

Auxiliary space complexity: O(1).

Why: nextNum scans at most 10 digits initially; its result is at most 810, so later scans use at most three digits. Floyd’s two pointers stay within a fixed, finite state space, and only scalar values are stored.
