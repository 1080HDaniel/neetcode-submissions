# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        def dfs(root):
            if not root:
                return 0
            if p.val > root.val and q.val > root.val:
                return dfs(root.right)
            if p.val < root.val and q.val < root.val:
                return dfs(root.left)
            if p.val == root.val:
                return p
            if q.val == root.val:
                return q
            return root
        return dfs(root)

            