# 94. Binary Tree Inorder Traversal

Easy · Stack / Tree / Depth-First Search / Binary Tree

[Original problem](https://leetcode.com/problems/binary-tree-inorder-traversal/) · Confirmed Accepted: None

[Python solution](solution.py)

Code is copied from my practice journal; it may include ChatGPT assistance. LeetCode supplies the node types and submission environment.

## Complexity Analysis

Time complexity: O(n), where n is the number of tree nodes.

Auxiliary space complexity: O(h) for the recursion stack, where h is the tree height; O(n) worst case. The returned list uses O(n) output space.

Why: dfs visits each node once. Recursive calls use one stack frame per level; a skewed tree has height n and a balanced tree has height O(log n).
