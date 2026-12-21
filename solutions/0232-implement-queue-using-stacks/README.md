# 232. Implement Queue using Stacks

Easy · Stack / Design / Queue

[Original problem](https://leetcode.com/problems/implement-queue-using-stacks/) · Confirmed Accepted: None

Python could not be exported because the journal code has a syntax error.

## Complexity Analysis

Time complexity: push and empty are O(1); pop and peek are amortized O(1), with O(n) worst case when move transfers n items. Across m operations, total time is O(m).

Auxiliary space complexity: O(n) for the queued items in the two stacks.

Why: Each item moves from stack_in to stack_out at most once, so transfer cost is amortized across operations. Both stacks together hold at most n queue items.
