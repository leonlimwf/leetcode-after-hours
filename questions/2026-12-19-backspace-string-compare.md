# 844. Backspace String Compare

Assigned: **2026-12-19** · **Easy**

Topics: Two Pointers / String / Stack / Simulation

[Open on LeetCode](https://leetcode.com/problems/backspace-string-compare/)

Status: **Accepted**

## Problem Statement

Given two strings s and t, return true if they are equal when typed into empty text editors. The character # represents a backspace.


## Input and Output

Input  Two strings s and t containing lowercase English letters and # characters.

Output  Return true if both strings are equal after applying backspaces; otherwise, return false.


## Examples

| # | Input | Output | Why it works |
| --- | --- | --- | --- |
| 1 | s = "ab#c", t = "ad#c" | true | After backspaces, both strings become "ac". |
| 2 | s = "ab##", t = "c#d#" | true | After backspaces, both strings are empty. |
| 3 | s = "a#c", t = "b" | false | The strings become "c" and "b". |

## Constraints

1 <= s.length, t.length <= 200. Both strings contain only lowercase English letters and #.


## First Instinct

What approach would you try first, and why?

Try it before reading a solution. Write your approach and code in your private journal.

[Archived solution and complexity](../solutions/0844-backspace-string-compare/README.md)
