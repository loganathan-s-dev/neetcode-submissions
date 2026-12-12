class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums)-1
        minVal = nums[0]
        while(l<=r):
            mid = (r-l)//2 + l
            if nums[mid] < minVal:
                minVal = nums[mid]
                r = mid - 1
            else:
                l = mid+1
        return minVal


        