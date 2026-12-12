# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def commonNode(self, root, p, q):
        if not root:
            return (None, (0, 0))
        left, Lfound = self.commonNode(root.left, p, q)
        right, Rfound = self.commonNode(root.right, p, q)
        print(root.val, (left, Lfound), (right, Rfound))
        if left:
            return (left, (1,1))
        if right:
            return (right, (1,1))
        foundP = Lfound[0] or Rfound[0] or (root.val == p.val)
        foundQ = Lfound[1] or Rfound[1] or (root.val == q.val)
        if foundP and foundQ:
            return (root, (1, 1))
        return (None, (int(foundP), int(foundQ)))
    
    def LCA(self, root, node, p, q):
        if not root or not node:
            return float('inf')
        if root == node:
            if node.val == p.val or node.val == q.val:
                return (node, node.val)
            return (node, node.val)
        if node.val < root.val:
            lef = self.LCA(root.left, node, p, q)
            if lef[1] < root.val:
                return lef[0],  lef[1] 
            else:
                return root, root.val

        else:
            rig = self.LCA(root.right, node, p, q)
            if rig[1] < root.val:
                return rig[0],  rig[1] 
            else:
                return root, root.val
        



    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        common = self.commonNode(root, p, q)
        return common[0]

        