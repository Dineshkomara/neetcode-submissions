# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        self.res=False
        def issame(p,q):
            if not p and not q:
                return True
            if not p or not q:
                return False
            return p.val==q.val and issame(p.left,q.left) and issame(p.right,q.right)
        def dfs(node):
            if not node:
                return
            if node.val== subRoot.val:
                self.res = self.res or issame(node,subRoot)
            dfs(node.left)
            dfs(node.right)
        dfs(root)
        return self.res