# 1768. Merge Strings Alternately

Assigned: **2026-12-14** · **Easy**

Topics: Two Pointers / String

[Open on LeetCode](https://leetcode.com/problems/merge-strings-alternately/)

Status: **Accepted**

## Problem Statement

You are given two strings, word1 and word2. Merge them by alternating characters, starting with a character from word1. If one string is longer, append its remaining characters. Return the merged string.


## Input and Output

Input  Two strings, word1 and word2.

Output  Return their alternating merge, followed by any remaining characters.


## Examples

| # | Input | Output | Why it works |
| --- | --- | --- | --- |
| 1 | word1 = "abc", word2 = "pqr" | "apbqcr" | Take one character from each string in turn. |
| 2 | word1 = "ab", word2 = "pqrs" | "apbqrs" | Append the remaining characters from word2. |

## Constraints

1 <= word1.length, word2.length <= 100; word1 and word2 consist of lowercase English letters.


## First Instinct

What approach would you try first, and why?

Try it before reading a solution. Write your approach and code in your private journal.

[Archived solution and complexity](../solutions/1768-merge-strings-alternately/README.md)
