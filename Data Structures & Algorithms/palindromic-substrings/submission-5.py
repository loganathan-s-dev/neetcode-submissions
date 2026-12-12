class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        count = n
        strMat = [[False] * n for i in range(n)]

        for i in range(n):
            strMat[i][i] = True

        
        for leng in range(2, n+1):
            for i in range(0, n-leng+1):
                j = i + leng - 1
                if s[i] == s[j] and ((j-i+1) == 2 or strMat[i+1][j-1]):
                    strMat[i][j] = 1
                    count += 1

        return count
                
        
        