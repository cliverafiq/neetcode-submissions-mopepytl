# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        dummy = ListNode(0, head)
        slow = head
        fast = head
        prev = dummy
        dist = 0

        while fast:
            if dist != n:
                fast = fast.next
                dist += 1
            else:
                fast = fast.next
                prev = slow
                slow = slow.next
        
        prev.next = slow.next

        return dummy.next
