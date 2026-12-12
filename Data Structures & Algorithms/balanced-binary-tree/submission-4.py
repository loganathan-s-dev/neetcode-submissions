# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def height(self, node):
        if not node:
            return 0, True
        l, lBal = (self.height(node.left)[0] + 1, self.height(node.left)[1]) if node.left else (0, True)
        r, rBal = (self.height(node.right)[0] + 1 , self.height(node.right)[1]) if node.right else (0, True)
        h = max(l, r)
        isBal = abs(l-r) <= 1
        return h, lBal and rBal and isBal

    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        return self.height(root)[1]
        
        
        
        