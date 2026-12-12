class Solution:
    def rob(self, nums: List[int]) -> int:
        maxi = 0
        memo = {}
        def check(i):
            nonlocal maxi, memo
            if i >= len(nums):
                return 0
            if i in memo:
                return memo[i]
            memo[i] = max(nums[i] + check(i+2), check(i+1))
            return memo[i]
            
        
        return check(0)

            
            

        