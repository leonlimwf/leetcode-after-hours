# 94. Binary Tree Inorder Traversal

Assigned: **2026-12-18** · **Easy**

Topics: Stack / Tree / Depth-First Search / Binary Tree

[Open on LeetCode](https://leetcode.com/problems/binary-tree-inorder-traversal/)

Status: **Accepted**

## Problem Statement

Given the root of a binary tree, return a list of its node values in inorder order: traverse the left subtree, visit the current node, then traverse the right subtree.


## Input and Output

Input  The root of a binary tree, represented in level order; it may be empty.

Output  Return the node values in inorder: left subtree, current node, right subtree.


## Examples

| # | Input | Output | Why it works |
| --- | --- | --- | --- |
| 1 | root = [1, null, 2, 3] | [1, 3, 2] | Inorder visits the left subtree, then node 1, then its right subtree. |
| 2 | root = [1, 2, 3, 4, 5, null, 8, null, null, 6, 7, 9] | [4, 2, 6, 5, 7, 1, 3, 9, 8] | Each left subtree is visited before its node, then its right subtree. |

## Constraints

0 <= number of nodes <= 100; -100 <= Node.val <= 100.


## First Instinct

What approach would you try first, and why?

Try it before reading a solution. Write your approach and code in your private journal.

[Archived solution and complexity](../solutions/0094-binary-tree-inorder-traversal/README.md)
