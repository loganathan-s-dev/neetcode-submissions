"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        visited = {}
        def dfs(node1):
            if not node1:
                return None
            if node1 in visited:
                return visited[node1]
            
            newNode = Node(node1.val)
            visited[node1] = newNode
            print(node1.val)
            for i in node1.neighbors:
                adj = dfs(i)
                if adj:
                    newNode.neighbors.append(adj)
            return newNode
        
        return dfs(node)




        