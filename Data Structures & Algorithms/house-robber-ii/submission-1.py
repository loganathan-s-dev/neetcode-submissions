class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        memo = {}

        def dfs(i, arr):
            nonlocal memo
            if i >= len(arr):
                return 0
            if i in memo:
                return memo[i]
            memo[i] = max(arr[i] + dfs(i+2, arr), dfs(i+1, arr))
            print(i, memo[i])
            return memo[i]
        
        withFirst = dfs(0, nums[:-1])
        memo = {}
        withLast =  dfs(0, nums[1:])
        print(withFirst, withLast)
        return max(withFirst, withLast)


    