# 1480. Running Sum of 1d Array

Assigned: **2026-12-07** · **Easy**

Topics: Array / Prefix Sum

[Open on LeetCode](https://leetcode.com/problems/running-sum-of-1d-array/)

Status: **Accepted**

## Problem Statement

Given an array nums, return its running sum, where each position contains the sum of nums from the beginning through that position. Try this independently before reading a solution.


## Input and Output

Input  An integer array nums.

Output  The running sum of nums, where runningSum[i] is the sum of nums[0] through nums[i].


## Examples

| # | Input | Output | Why it works |
| --- | --- | --- | --- |
| 1 | nums = [1,2,3,4] | [1,3,6,10] | Each output accumulates the values from the beginning. |
| 2 | nums = [1,1,1,1,1] | [1,2,3,4,5] | The running total increases by 1 at each position. |
| 3 | nums = [3,1,2,10,1] | [3,4,6,16,17] | Each position includes all values up to that index. |

## Constraints

1 <= nums.length <= 1000; -10^6 <= nums[i] <= 10^6.


## First Instinct

What approach would you try first, and why?

Try it before reading a solution. Write your approach and code in your private journal.

[Archived solution and complexity](../solutions/1480-running-sum-of-1d-array/README.md)
