# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        temp = []
        def dfs(root):
            if not root:
                return 0
            temp.append(root.val)
            left = dfs(root.left)
            right = dfs(root.right)
        dfs(root)
        temp.sort()
        return temp[k-1]
            
        