# 1572. Matrix Diagonal Sum

Assigned: **2026-12-09** · **Easy**

Topics: Array / Matrix

[Open on LeetCode](https://leetcode.com/problems/matrix-diagonal-sum/)

Status: **Accepted**

## Problem Statement

Given a square integer matrix mat, return the sum of its primary-diagonal elements and its secondary-diagonal elements. Count a center element only once when the matrix has an odd size. Try this independently before reading a solution.


## Input and Output

Input  A square integer matrix mat.

Output  The sum of all elements on both diagonals, with the center counted once.


## Examples

| # | Input | Output | Why it works |
| --- | --- | --- | --- |
| 1 | mat = [[1,2,3],[4,5,6],[7,8,9]] | 25 | The primary and secondary diagonals sum to 25; the center is counted once. |
| 2 | mat = [[1,1,1,1],[1,1,1,1],[1,1,1,1],[1,1,1,1]] | 8 | The two diagonals contain eight distinct cells. |

## Constraints

1 <= n <= 100; n == mat.length == mat[i].length; 1 <= mat[i][j] <= 100.


## First Instinct

What approach would you try first, and why?

Try it before reading a solution. Write your approach and code in your private journal.

[Archived solution and complexity](../solutions/1572-matrix-diagonal-sum/README.md)
