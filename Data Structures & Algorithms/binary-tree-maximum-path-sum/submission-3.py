# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.max = float('-inf')
    def allPath(self, node, top=float('-inf')):
        if not node:
            return float('-inf')
        
        
        topC = 0 if top == float('-inf') else top

        

        
        root = node.val

        left = self.allPath(node.left, root+topC)
        leftC = 0 if left == float('-inf') else left
        right = self.allPath(node.right, root+topC)
        rightC = 0 if right == float('-inf') else right


        self.max = max(self.max, top, root, left, right, root+leftC, root+rightC, root+rightC+leftC, root+rightC+topC, root+leftC+topC)
        return max(root+rightC, root+leftC, root)
        
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.allPath(root)
        return self.max
        