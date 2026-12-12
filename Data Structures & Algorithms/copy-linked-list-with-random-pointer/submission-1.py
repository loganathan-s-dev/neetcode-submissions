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
        hashMap = {}
        cur = head
        while(cur):
            hashMap[cur] = Node(cur.val)
            cur = cur.next
        cur = head
        while(cur):
            newNode = hashMap[cur]
            newNode.next = hashMap.get(cur.next, None)
            newNode.random = hashMap.get(cur.random, None)
            cur = cur.next 
        return hashMap.get(head, None)
        