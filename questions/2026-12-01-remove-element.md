# 27. Remove Element

Assigned: **2026-12-01** · **Easy**

Topics: Array / Two Pointers

[Open on LeetCode](https://leetcode.com/problems/remove-element/)

Status: **Accepted**

## Problem Statement

Given an integer array nums and a value val, remove every occurrence of val in place. The order of the remaining values may change. Return k and place the values not equal to val in the first k positions; later positions do not matter. Try this independently before reading a solution.


## Input and Output

Input  An integer array nums and an integer val.

Output  Return k, the number of values not equal to val, and put those values in the first k positions.


## Examples

| # | Input | Output | Why it works |
| --- | --- | --- | --- |
| 1 | nums = [3,2,2,3], val = 3 | k = 2, nums = [2,2,_,_] | Two values remain; the other positions are ignored. |
| 2 | nums = [0,1,2,2,3,0,4,2], val = 2 | k = 5, nums = [0,1,3,0,4,_,_,_] | The first five values are those not equal to val. |

## Constraints

0 <= nums.length <= 100; 0 <= nums[i] <= 50; 0 <= val <= 100.


## First Instinct

What approach would you try first, and why?

Try it before reading a solution. Write your approach and code in your private journal.

[Archived solution and complexity](../solutions/0027-remove-element/README.md)
