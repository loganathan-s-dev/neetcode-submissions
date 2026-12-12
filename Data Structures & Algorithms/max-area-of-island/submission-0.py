class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        def dfs(grid, i, j):
            if i < 0 or i>len(grid)-1 or j < 0 or j> len(grid[0]) -1 or grid[i][j] == 0 or grid[i][j] == -1:
                return 0
            val = grid[i][j]
            grid[i][j] = -1
            return val + dfs(grid, i+1, j) +dfs(grid, i-1, j) + dfs(grid, i, j+1)+ dfs(grid, i, j-1)
        maxi = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                maxi = max(maxi, dfs(grid, i, j))
        return maxi