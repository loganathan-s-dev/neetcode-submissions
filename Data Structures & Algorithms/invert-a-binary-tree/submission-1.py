# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def BFS(self, node):
        left = right = None
        if not node:
            return None

        if node.right:
            left = self.BFS(node.right) 
        if node.left:
            right = self.BFS(node.left)
        node.left = left
        node.right = right
        return node
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        return self.BFS(root)
        