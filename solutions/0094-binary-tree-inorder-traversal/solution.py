# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        res = []
        def dfs(node):
            if not node:
                return
            # Traverse left subtree
            dfs(node.left)
            # Process current node
            res.append(node.val)
            # Traverse right subtree
            dfs(node.right)
        dfs(root)
        return res
