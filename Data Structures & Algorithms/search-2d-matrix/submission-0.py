class Solution:
    def indexRowCol(self,matrix, zero_index ):
        ROW = len(matrix)
        COL = len(matrix[0])
        col = (zero_index) % COL
        row = (zero_index) // COL
        print(zero_index, row, col)
        return row, col

    def binarySearchMatrix(self, matrix, target, l, r):
        if l > r:
            return False
        mid = l + (r - l) // 2
        row, col = self.indexRowCol(matrix, mid)
        if matrix[row][col] == target:
            return True
        elif target > matrix[row][col]:
            return self.binarySearchMatrix(matrix, target, mid+1, r)
        else:
            return self.binarySearchMatrix(matrix, target, l, mid-1)
        
        
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        ROW = len(matrix)
        COL = len(matrix[0])
        return self.binarySearchMatrix(matrix, target, 0, ROW*COL-1)


        