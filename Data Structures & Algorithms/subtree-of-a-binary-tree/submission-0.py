# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        self.res=False
        def compare(p,q):
            if not p and not q:
                return True
            if (not p or not q) or p.val!=q.val:
                return False
            return compare(p.left,q.left) and compare(p.right,q.right)
        def traversal(root,subRoot):
            if not root:
                return
            if root.val==subRoot.val:
                self.res=self.res or compare(root,subRoot)
            if self.res:
                return
            traversal(root.left,subRoot)
            traversal(root.right,subRoot)
        traversal(root,subRoot)
        return self.res
