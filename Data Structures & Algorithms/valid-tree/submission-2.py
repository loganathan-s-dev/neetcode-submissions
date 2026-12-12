class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n-1:
            return False

        hashMap = {i: set() for i in range(n)}
        for a, b in edges:
            hashMap[a].add(b)
            hashMap[b].add(a)

        visited = set()

        def dfs(node, parent):
            visited.add(node)
            for i in hashMap[node]:
                if i == parent:
                    continue
                if i in visited:
                    return False
                if not dfs(i, node):
                    return False
            return True
                

        return dfs(0, -1) and len(visited) == n
         
            


                
        