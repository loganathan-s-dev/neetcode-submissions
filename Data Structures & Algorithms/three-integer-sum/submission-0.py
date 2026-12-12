class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums_map = {val:i for i, val in enumerate(nums)}
        res = set()
        for i, val1 in enumerate(nums):
            for j, val2 in enumerate(nums[i+1:]):
                temp_sum = val1 + val2
                need = 0 - temp_sum
                if need in nums_map and (nums_map[need] != i and nums_map[need] != j+i+1):
                    res.add(tuple(sorted([val1, val2, need])))
        return [list(i) for i in res]
                    


        