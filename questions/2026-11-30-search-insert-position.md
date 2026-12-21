# 35. Search Insert Position

Assigned: **2026-11-30** · **Easy**

Topics: Array / Binary Search

[Open on LeetCode](https://leetcode.com/problems/search-insert-position/)

Status: **Accepted**

## Problem Statement

Given a sorted array of distinct integers nums and a target, return the target index if found; otherwise return its insertion index to keep nums sorted. Try this independently before reading a solution.


## Input and Output

Input  A sorted integer array nums and an integer target.

Output  The index of target, or the position where target should be inserted.


## Examples

| # | Input | Output | Why it works |
| --- | --- | --- | --- |
| 1 | nums = [1,3,5,6], target = 5 | 2 | The target is already at index 2. |
| 2 | nums = [1,3,5,6], target = 2 | 1 | The target belongs between 1 and 3. |
| 3 | nums = [1,3,5,6], target = 7 | 4 | The target belongs after the last value. |

## Constraints

1 <= nums.length <= 10^4; -10^4 <= nums[i], target <= 10^4; nums is sorted in ascending order and contains distinct values.


## First Instinct

What approach would you try first, and why?

Try it before reading a solution. Write your approach and code in your private journal.

[Archived solution and complexity](../solutions/0035-search-insert-position/README.md)
