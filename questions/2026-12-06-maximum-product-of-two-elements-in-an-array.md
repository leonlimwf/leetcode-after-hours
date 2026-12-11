# 1464. Maximum Product of Two Elements in an Array

Assigned: **2026-12-06** · **Easy**

Topics: Array / Sorting / Heap (Priority Queue)

[Open on LeetCode](https://leetcode.com/problems/maximum-product-of-two-elements-in-an-array/)

Status: **Accepted**

## Problem Statement

Choose two different indices in nums. For each selected value, subtract 1; return the largest product of the two results. Try this independently before reading a solution.


## Input and Output

Input  An integer array nums.

Output  The maximum product from any two distinct array values after subtracting 1 from each.


## Examples

| # | Input | Output | Why it works |
| --- | --- | --- | --- |
| 1 | nums = [3,4,5,2] | 12 | Using 4 and 5 gives (4 - 1) × (5 - 1) = 12. |
| 2 | nums = [1,5,4,5] | 16 | Using the two values 5 gives (5 - 1) × (5 - 1) = 16. |
| 3 | nums = [3,7] | 12 | The only pair gives (3 - 1) × (7 - 1) = 12. |

## Constraints

2 <= nums.length <= 500; 1 <= nums[i] <= 10^3.


## First Instinct

What approach would you try first, and why?

Try it before reading a solution. Write your approach and code in your private journal.

[Archived solution and complexity](../solutions/1464-maximum-product-of-two-elements-in-an-array/README.md)
