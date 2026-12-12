# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        if not root:
            return ""
        q = deque([root])
        
        res = f"{root.val}"
        while q:
            node = q.popleft()

            if node:
                left = node.left
                right = node.right
                q.extend([left, right])
                leftStr = str(left.val) if left else " "
                rightStr =  str(right.val) if right else " "
                res += ("S" + leftStr + "S" + rightStr)
        return res

        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        if data == "":
            return None
        data = data.split("S")
        print(data)
        root = TreeNode(data[0])
        q = deque([root])
        idx = 0
        
        while (q and idx+2< len(data)):
            node = q.popleft()
            
            if node:
                node.left = TreeNode(data[idx+1]) if data[idx+1] != " " else None
                node.right = TreeNode(data[idx+2]) if data[idx+2] != " " else None
                
                q.extend([node.left, node.right])
                idx += 2
        return root

        

