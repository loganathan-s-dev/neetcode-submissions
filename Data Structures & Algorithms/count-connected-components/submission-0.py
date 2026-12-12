class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = {i: set() for i in range(n)}
        for a, b in edges:
            adj[a].add(b)
            adj[b].add(a)
        
        visited = [0] * n
        
        def dfs(i):
            visited[i] = 1
            for node in adj[i]:
                if not visited[node]:
                    dfs(node)
        
        count = 0
        
        for i in range(n):
            if visited[i] == 0:
                count += 1
                dfs(i)

        return count
        

                



        




            



        