class Solution:
    def mergeTwoLists(self, list1, list2):
        if not list1:
            return list2
        if not list2:
            return list1

        cur1, cur2 = list1, list2

        # pick head, advance the winner by one
        if cur1.val <= cur2.val:
            head = prev = cur1
            cur1 = cur1.next
        else:
            head = prev = cur2
            cur2 = cur2.next

        while cur1 and cur2:
            if cur1.val <= cur2.val:
                prev.next = cur1
                prev = cur1
                cur1 = cur1.next
            else:
                prev.next = cur2
                prev = cur2
                cur2 = cur2.next

        prev.next = cur1 if cur1 else cur2
        return head