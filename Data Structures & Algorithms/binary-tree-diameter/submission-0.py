# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.diameter = 0
    def DFS(self, root, level = 0 ):
        if not root:
            return 0
        left = self.DFS(root.left, level+1)
        right = self.DFS(root.right, level+1)
        totalHeight = max(left, right) + level
        nodeDia = left+ right
        self.diameter = max(self.diameter, totalHeight, nodeDia)
        
        return max(left, right) + 1

    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.DFS(root, 0)
        
        return self.diameter
        