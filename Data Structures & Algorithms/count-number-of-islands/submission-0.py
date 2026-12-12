class Solution:
    def visitIsland(self, grid, row, col):
        def dfs(r, c):
            if r<0 or c<0 or r>=len(grid) or c >= len(grid[0]) or grid[r][c] != "1":
                return
            
            grid[r][c] = "#"
            dfs(r+1, c) 
            dfs(r-1, c) 
            dfs(r, c+1) 
            dfs(r, c-1)
        dfs(row, col) 



    def numIslands(self, grid: List[List[str]]) -> int:
        count = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "1":
                    count += 1
                    self.visitIsland(grid, i, j)
        return count



        