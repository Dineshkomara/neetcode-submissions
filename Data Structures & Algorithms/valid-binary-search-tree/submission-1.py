# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        self.res=[]
        def traversal(root):
            if not root:
                return  
            traversal(root.left)
            self.res.append(root.val)
            traversal(root.right)
        traversal(root)
        b=[x for x in self.res]
        b.sort()
        if len(b)!=len(set(b)):
            return False
        if self.res==b:
            return True
        return False
