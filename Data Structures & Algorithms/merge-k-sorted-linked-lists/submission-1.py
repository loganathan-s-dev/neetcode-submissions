# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        head_dummy = tail = ListNode()
        heap = []
        counter = 0
        for i in lists:
            i_cur = i
            while i_cur:
                heapq.heappush(heap, (i_cur.val, counter, i_cur))
                i_cur = i_cur.next
                counter+=1
        while heap:
            val, counter, node = heapq.heappop(heap)
            tail.next = node
            tail = node
            

        return head_dummy.next 
                    
            
            



        