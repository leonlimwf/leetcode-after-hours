# 933. Number of Recent Calls

Easy · Design / Queue / Data Stream

[Original problem](https://leetcode.com/problems/number-of-recent-calls/) · Confirmed Accepted: None

[Python solution](solution.py)

Code is copied from my practice journal; it may include ChatGPT assistance. LeetCode supplies the node types and submission environment.

## Complexity Analysis

Time complexity: Amortized O(1) per ping and O(m) total across m calls; a single ping can take O(m) if it removes many expired timestamps.

Auxiliary space complexity: O(w) for w timestamps still in the 3000 ms window, with O(m) worst case over m calls.

Why: Each ping is appended once and each timestamp is removed at most once. Deque append/popleft and len are O(1); the queue stores only active timestamps. The returned count is O(1) output space.
