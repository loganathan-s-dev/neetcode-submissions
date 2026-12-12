# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def DFS(self, node):
        left = right = 0
        if not node: 
            return 0
        if node.left:
            left = self.DFS(node.left)
        if node.right:
            right = self.DFS(node.right)

        return max(left, right) + 1
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        return self.DFS(root)

        