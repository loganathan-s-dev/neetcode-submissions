class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        sudoko_map = {}
        for i in range(1, 4):
            for j in range(1, 4):
                sudoko_map[f"r{(i-1)*3+j}"] = []
                sudoko_map[f"c{(i-1)*3+j}"] = []
                sudoko_map[f"g{i}{j}"] = []

    
        for i in range(1, 10):
            for j in range(1, 10):
                sudoko_map[f"r{i}"] += [board[i-1][j-1]]
                sudoko_map[f"c{i}"] += [board[j-1][i-1]]
                sudoko_map[f"g{(i-1)//3+1}{(j-1)//3+1}"] += [board[i-1][j-1]]

        for i in sudoko_map.values():
            freq_map = {}
            for j in i:
                if j != "." and j in freq_map:
                    return False
                else:
                    freq_map[j] = 1
        
        return True


        