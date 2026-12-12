class Solution:
    def climbStairs(self, n: int) -> int:
        ways = [0] * (n+1)
        for i in range(1, n+1):
            if i <= 2:
                ways[i] = i
                continue
            ways[i] = ways[i-1] + ways[i-2]
        return ways[-1]
            
        