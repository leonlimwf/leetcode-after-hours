# 389. Find the Difference

Easy · Hash Table / String / Bit Manipulation / Sorting

[Original problem](https://leetcode.com/problems/find-the-difference/) · Confirmed Accepted: None

[Python solution](solution.py)

Code is copied from my practice journal; it may include ChatGPT assistance. LeetCode supplies the node types and submission environment.

## Complexity Analysis

Time complexity: O(n) average, where n = len(s) and len(t) = n + 1.

Auxiliary space complexity: O(1) for the fixed lowercase-English alphabet; it is O(k) for a general alphabet of k symbols.

Why: Counter(s) scans s, then the loop scans t with average O(1) dictionary lookups and updates. The frequency table has at most 26 keys under the constraints; the returned single character uses O(1) output space.
