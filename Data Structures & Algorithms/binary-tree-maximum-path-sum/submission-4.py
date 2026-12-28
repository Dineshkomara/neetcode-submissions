# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.res=float("-inf")
        def traverse(root):
            if not root:
                return 0
            left=traverse(root.left)
            right=traverse(root.right)
            self.res=max(self.res,root.val+left+right,root.val,root.val+left,root.val+right)
            return max(root.val+max(left,right),root.val)
        traverse(root)
        return self.res