# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverse(self, head):
        prev, cur = None, head
        while(cur):
            temp = cur.next
            cur.next = prev
            prev = cur
            cur = temp
        return prev

    def getLen(self, head):
        cur = head
        count = 0 
        while(cur):
            count+=1
            cur = cur.next
        return count

    def printList(self, head):
        cur = head
        
        while(cur):
            print(cur.val, end = " ")
            cur = cur.next
        print()
            
    def reorderList(self, head: Optional[ListNode]) -> None:
        listLen = self.getLen(head)
        head2 = head
        for i in range(-(-listLen//2)):
            head2 = head2.next
        self.printList(head2)
        reversedHead = self.reverse(head2)
        self.printList(reversedHead)
        dummy = node = ListNode()
        head1 = head
        while(reversedHead):
            node.next = head1
            head1 = head1.next
            node.next.next = reversedHead
            reversedHead = reversedHead.next
            node = node.next.next
            
        if head1:
            node.next = head1
            node.next.next =None
        else:
            node.next = None
        head = dummy.next
            

        