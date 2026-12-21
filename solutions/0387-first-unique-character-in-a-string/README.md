# 387. First Unique Character in a String

Easy · Hash Table / String / Counting

[Original problem](https://leetcode.com/problems/first-unique-character-in-a-string/) · Confirmed Accepted: None

[Python solution](solution.py)

Code is copied from my practice journal; it may include ChatGPT assistance. LeetCode supplies the node types and submission environment.

## Complexity Analysis

Time complexity: O(n), where n is len(s).

Auxiliary space complexity: O(1) for the fixed 26-letter lowercase alphabet.

Why: Counter(s) counts the characters in one pass and the second loop checks them in another pass. The frequency table has at most 26 entries.
