# 933. Number of Recent Calls

Assigned: **2026-12-12** · **Easy**

Topics: Design / Queue / Data Stream

[Open on LeetCode](https://leetcode.com/problems/number-of-recent-calls/)

Status: **Accepted**

## Problem Statement

Implement a counter that stores request times. For each increasing ping time t, return how many requests fall in the inclusive interval [t - 3000, t]. Try this independently before reading a solution.


## Input and Output

Input  A strictly increasing sequence of request times, supplied one at a time as ping(t).

Output  For each ping(t), the number of requests in [t - 3000, t].


## Examples

| # | Input | Output | Why it works |
| --- | --- | --- | --- |
| 1 | ping(1), ping(100), ping(3001), ping(3002) | [1, 2, 3, 3] | At each time, count requests no more than 3000 milliseconds old. |
| 2 | ping(1), ping(3001) | [1, 2] | Time 1 is exactly at the inclusive boundary for ping(3001). |

## Constraints

1 <= t <= 10^9; each ping time is strictly larger than the previous one; at most 10^4 calls to ping are made.


## First Instinct

What approach would you try first, and why?

Try it before reading a solution. Write your approach and code in your private journal.

[Archived solution and complexity](../solutions/0933-number-of-recent-calls/README.md)
