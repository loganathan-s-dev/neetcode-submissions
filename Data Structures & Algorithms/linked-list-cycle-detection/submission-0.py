# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        cur = head
        hashMap = {}
        count = 0
        while(cur and cur not in hashMap):
            hashMap[cur] = count
            count += 1
            cur = cur.next
            
        return cur in hashMap

        