# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        q=[]
        q.append((root, 0))
        res = []
        while q:
            node, lvl = q.pop(0)
            if node.left:
                q.append((node.left, lvl+1))
            if node.right:
                q.append((node.right, lvl+1))
            if lvl == len(res):
                res.append([node.val])
            else: 
                res[lvl].append(node.val)
        return res






        