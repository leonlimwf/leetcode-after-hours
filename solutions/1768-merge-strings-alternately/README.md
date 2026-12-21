# 1768. Merge Strings Alternately

Easy · Two Pointers / String

[Original problem](https://leetcode.com/problems/merge-strings-alternately/) · Confirmed Accepted: None

[Python solution](solution.py)

Code is copied from my practice journal; it may include ChatGPT assistance. LeetCode supplies the node types and submission environment.

## Complexity Analysis

Time complexity: O(min(m, n)^2 + m + n) in the worst case.

Auxiliary space: O(m + n) excluding the returned string, due to temporary suffix slices and string copies. The returned output itself uses O(m + n) space.

Why: The loop runs min(m, n) times. Each res += copies the growing immutable string, so copied prefixes sum to O(min(m, n)^2); appending the remaining suffixes adds O(m + n).
