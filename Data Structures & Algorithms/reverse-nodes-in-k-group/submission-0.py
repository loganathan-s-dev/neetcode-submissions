class Solution:
    def count(self, head):
        count = 0
        while head:
            count += 1
            head = head.next
        return count

    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        leng = self.count(head)
        dummy = ListNode(0, head)
        group_prev = dummy

        while leng >= k:
            prev, cur = None, group_prev.next
            for _ in range(k):
                nxt = cur.next
                cur.next = prev
                prev = cur
                cur = nxt
            tail = group_prev.next
            tail.next = cur          
            group_prev.next = prev   
            group_prev = tail        
            leng -= k

        return dummy.next