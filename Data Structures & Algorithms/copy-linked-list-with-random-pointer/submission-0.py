"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        
        saved = {None : None}
        curr = head

        while curr:
            saved[curr] = Node(curr.val)
            curr = curr.next
        
        curr = head
        while curr:
            saved[curr].next = saved[curr.next]
            saved[curr].random = saved[curr.random]
            curr = curr.next
        
        return saved[head]