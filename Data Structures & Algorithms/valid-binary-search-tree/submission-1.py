# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        if not root:
            return False
        
        res = self.check(root, float('-inf'), float('inf'))

        return res
    
    def check(self, node, low, high):

        if not node:
            return True
        elif node.val >= high or node.val <= low:
            return False
        
        h = min(high, node.val)
        l = max(low, node.val)

        left = self.check(node.left, low, h)
        right = self.check(node.right, l, high)

        return left and right
