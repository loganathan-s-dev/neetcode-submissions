class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod =[1] * len(nums)
        intrim_prod = 1
        for i in range(len(nums)):
            prod[i] = intrim_prod
            intrim_prod *= nums[i]

        intrim_prod = 1
        for i in range(len(nums)-1, -1, -1):
            prod[i] *= intrim_prod
            intrim_prod *= nums[i]
        return prod


        