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
        
        if not head:
            return None

        copied = {}

        curr = head
        while curr:
            copied[curr] = Node(curr.val, None, None)
            curr = curr.next
        
        curr = head
        while curr:
            if curr.next == None:
                copied[curr].next = None
            else:
                copied[curr].next = copied[curr.next]
            if curr.random == None:
                copied[curr].random = None
            else:
                copied[curr].random = copied[curr.random]
            curr = curr.next
        
        return copied[head]
        
        

