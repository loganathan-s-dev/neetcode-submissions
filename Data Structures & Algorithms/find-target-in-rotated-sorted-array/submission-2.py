class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        while l < r:
            mid = (l + r) // 2
            if nums[mid] > nums[r]:
                l = mid + 1
            elif nums[mid] < nums[r]:
                r = mid
            else:
                r -= 1  # nums[mid] == nums[r]; can't tell which side, shrink safely
        return l
    
    def binSearch(self, nums: List[int], target, l, r) -> int:
        while l <= r:
            mid = (l + r) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] > target:
                r = mid - 1
            else:
                l = mid + 1
        return -1
    

    def search(self, nums: List[int], target: int) -> int:
        l_idx = self.findMin(nums)
        print(l_idx)
        if l_idx == 0:
            return self.binSearch(nums, target, 0 , len(nums)-1)
        if target >= nums[0] and target <= nums[l_idx - 1]:
            return self.binSearch(nums, target, 0, l_idx - 1)
        return self.binSearch(nums, target, l_idx, len(nums)-1)


        