# 232. Implement Queue using Stacks

Assigned: **2026-12-15** · **Easy**

Topics: Stack / Design / Queue

[Open on LeetCode](https://leetcode.com/problems/implement-queue-using-stacks/)

Status: **Accepted**

## Problem Statement

Implement a first-in, first-out queue using only two stacks. Support push to the back, pop and peek at the front, and checking whether the queue is empty. Use only standard stack operations. Try this independently before reading a solution. Follow-up: Can each operation run in amortized O(1) time?


## Input and Output

Input  A sequence of MyQueue operations, including values passed to push(x).

Output  Return the front value for peek and pop, and whether the queue is empty for empty; push has no return value.


## Examples

| # | Input | Output | Why it works |
| --- | --- | --- | --- |
| 1 | MyQueue(), push(1), push(2), peek(), pop(), empty() | [null, null, null, 1, 1, false] | After pushing 1 then 2, the front is 1; pop removes it and the queue is not empty. |

## Constraints

1 <= x <= 9; at most 100 calls are made; all pop and peek calls are valid.


## First Instinct

What approach would you try first, and why?

Try it before reading a solution. Write your approach and code in your private journal.

[Archived solution and complexity](../solutions/0232-implement-queue-using-stacks/README.md)
