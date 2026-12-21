# 844. Backspace String Compare

Easy · Two Pointers / String / Stack / Simulation

[Original problem](https://leetcode.com/problems/backspace-string-compare/) · Confirmed Accepted: None

[Python solution](solution.py)

Code is copied from my practice journal; it may include ChatGPT assistance. LeetCode supplies the node types and submission environment.

## Complexity Analysis

Time complexity: O(m + n), where m = len(s) and n = len(t).

Auxiliary space complexity: O(1).

Why: Each index only moves left, so both strings are scanned once. Only the two indices and two skip counters are stored.
