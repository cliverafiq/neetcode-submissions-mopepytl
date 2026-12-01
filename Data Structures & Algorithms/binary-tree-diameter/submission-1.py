# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
       res = self.Depth(root, 0)
       return res[1]
    
    def Depth(self, root, res):

        if not root:
            return 0, 0

        left, lres = self.Depth(root.left, res)
        right, rres = self.Depth(root.right, res)

        res = max(lres, rres, left + right)

        return (1 + max(left, right), res)
        
    




