class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        def backtrack(r, c, i):
            if i == len(word):
                return True

            if r<0 or r>=len(board) or c<0 or c>=len(board[0]) or board[r][c] != word[i]:
                return False

            temp = board[r][c]
            board[r][c] = "#"                      
            
            found = backtrack(r+1, c, i+1) or backtrack(r-1, c, i+1) or backtrack(r, c+1, i+1) or backtrack(r, c-1, i+1)

            board[r][c] = temp

            return found

            
        for i in range(len(board)):
            for j in range(len(board[0])):
                found = backtrack(i, j, 0)
                if found:
                    return True
        return False




            


            






        