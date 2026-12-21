# 234. Palindrome Linked List

Easy · Linked List / Two Pointers / Stack / Recursion

[Original problem](https://leetcode.com/problems/palindrome-linked-list/) · Confirmed Accepted: None

[Python solution](solution.py)

Code is copied from my practice journal; it may include ChatGPT assistance. LeetCode supplies the node types and submission environment.

## Complexity Analysis

Time complexity: O(n), where n is the number of nodes.

Auxiliary space complexity: O(1).

Why: The slow/fast pointers find the midpoint, the second half is reversed in place, and at most n/2 node pairs are compared. No extra collection is allocated.
