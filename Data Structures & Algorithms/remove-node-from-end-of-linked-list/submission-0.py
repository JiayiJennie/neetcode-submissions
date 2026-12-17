# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        tail = ListNode()
        tail.next = head
        p1, p2 = tail, tail

        # p2 move n step ahead
        for i in range(n):
            p2 = p2.next
        
        while p2.next:
            p1 = p1.next
            p2 = p2.next
        if p1.next.next:
            p1.next = p1.next.next
        else:
            p1.next = None
        return tail.next

            

        