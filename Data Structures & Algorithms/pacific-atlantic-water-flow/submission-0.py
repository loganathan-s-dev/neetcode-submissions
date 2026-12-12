class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        pacific = set()
        atlantic = set()

        visited = [[0] * len(heights[0])] * len(heights)

        def dfs(i, j, prev = 0, ocean = None):
            if i < 0 or i >= len(heights) or j < 0 or j >= len(heights[0]):
                return
            if (i, j) in ocean:
                return
            if heights[i][j] < prev:
                return
            ocean.add((i, j))

            dfs(i+1, j, heights[i][j], ocean)
            dfs(i-1, j, heights[i][j], ocean)
            dfs(i, j+1, heights[i][j], ocean)
            dfs(i, j-1, heights[i][j], ocean)
        
        for i in range(len(heights)):
            for j in range(len(heights[0])):
                if i == 0 or j == 0:
                    pacific.add((i,j))
                if i == len(heights) - 1 or j == len(heights[0]) - 1:
                    atlantic.add((i,j))
        
        for node in list(atlantic):
            i, j = node[0], node[1]
            dfs(i+1, j, heights[i][j], atlantic)
            dfs(i-1, j, heights[i][j], atlantic)
            dfs(i, j+1, heights[i][j], atlantic)
            dfs(i, j-1, heights[i][j], atlantic)

        for node in list(pacific):
            i, j = node[0], node[1]
            dfs(i+1, j, heights[i][j], pacific)
            dfs(i-1, j, heights[i][j], pacific)
            dfs(i, j+1, heights[i][j], pacific)
            dfs(i, j-1, heights[i][j], pacific)
        
        result = [list(i) for i in atlantic.intersection(pacific)]
        
        return result

            

        