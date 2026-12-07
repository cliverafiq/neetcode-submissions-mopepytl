from collections import deque, defaultdict

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        
        if not root:
            return []
        
        q = deque()
        q.append(root)

        left = True
        level = defaultdict(list)
        i = 0

        while q:
            size = len(q)
            for _ in range(size):
                node = q.popleft()
                level[i].append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            if left:
                left = False
            else:
                level[i].reverse()
                left = True
            i += 1
        
        res = []

        for l in level.values():
            res.append(l)
        return res
