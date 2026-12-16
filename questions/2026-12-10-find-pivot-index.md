# 724. Find Pivot Index

Assigned: **2026-12-10** · **Easy**

Topics: Array / Prefix Sum

[Open on LeetCode](https://leetcode.com/problems/find-pivot-index/)

Status: **Accepted**

## Problem Statement

Given an integer array nums, find the leftmost index where the sum of values strictly before it equals the sum strictly after it. Return that index, or -1 if no such index exists. Try this independently before reading a solution.


## Input and Output

Input  An integer array nums.

Output  The leftmost pivot index, or -1 if none exists.


## Examples

| # | Input | Output | Why it works |
| --- | --- | --- | --- |
| 1 | nums = [1,7,3,6,5,6] | 3 | Both sides of index 3 sum to 11. |
| 2 | nums = [1,2,3] | -1 | No index has equal sums on both sides. |

## Constraints

1 <= nums.length <= 10^4; -1000 <= nums[i] <= 1000.


## First Instinct

What approach would you try first, and why?

Try it before reading a solution. Write your approach and code in your private journal.

[Archived solution and complexity](../solutions/0724-find-pivot-index/README.md)
