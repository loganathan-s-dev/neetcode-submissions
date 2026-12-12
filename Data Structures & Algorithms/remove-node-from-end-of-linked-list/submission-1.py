# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def getLen(self, head):
        length  = 0
        cur = head
        while(cur):
            length += 1
            cur = cur.next
        return length

    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length = self.getLen(head)
        removal = length - n
        print(removal)
        if removal == 0:
            return head.next
        cur = head
        for i in range(removal-1):
            cur = cur.next
        if cur.next:
            cur.next = cur.next.next
        else:
            cur.next = None
        return head
            

        