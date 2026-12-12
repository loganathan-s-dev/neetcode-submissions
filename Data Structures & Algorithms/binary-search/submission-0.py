class Solution:
    def binary_search(self,  nums, target, l, r):
        mid = (r-l)//2 + l
        print(mid, nums)
        if r-l+1 == 1 and nums[mid] != target:
            return -1
        if nums[mid] == target:
            return mid
        elif target > nums[mid]:
            return self.binary_search(nums, target, mid+1, r)
        else:
            return self.binary_search(nums, target, l, mid)
    def search(self, nums: List[int], target: int) -> int:
        return self.binary_search(nums, target, 0, len(nums)-1)
        