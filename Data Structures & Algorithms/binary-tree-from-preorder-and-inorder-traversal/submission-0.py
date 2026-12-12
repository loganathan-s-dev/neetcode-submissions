class Solution:
    def __init__(self):
        self.preorderIdx = 0

    def constructTree(self, preorder, inorder, inStart, inEnd, val_to_idx):
        if inStart > inEnd:
            return None

        rootVal = preorder[self.preorderIdx]
        self.preorderIdx += 1
        node = TreeNode(rootVal)

        mid = val_to_idx[rootVal]
        node.left = self.constructTree(preorder, inorder, inStart, mid - 1, val_to_idx)
        node.right = self.constructTree(preorder, inorder, mid + 1, inEnd, val_to_idx)
        return node

    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        self.preorderIdx = 0
        val_to_idx = {v: i for i, v in enumerate(inorder)}
        return self.constructTree(preorder, inorder, 0, len(inorder) - 1, val_to_idx)