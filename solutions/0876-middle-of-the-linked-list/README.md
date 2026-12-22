# 876. Middle of the Linked List

Easy · Linked List / Two Pointers

[Original problem](https://leetcode.com/problems/middle-of-the-linked-list/) · Confirmed Accepted: 2026-12-22

[Python solution](solution.py)

Code is copied from my practice journal; it may include ChatGPT assistance. LeetCode supplies the node types and submission environment.

## Complexity Analysis

Time complexity: O(n), where n is the number of nodes in the list.

Auxiliary space: O(1).

Why: fast advances two nodes and slow one per iteration, so the loop covers the list in linear time; only two node pointers are stored.
