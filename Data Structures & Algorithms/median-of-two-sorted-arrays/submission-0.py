class Solution:
    def findKth(self, A, B, k):
        if not A: return B[k-1]
        if not B: return A[k-1]
        if k == 1: return min(A[0], B[0])
        
        i = min(len(A), k // 2) - 1
        j = min(len(B), k // 2) - 1
        
        if A[i] <= B[j]:
            return self.findKth(A[i+1:], B, k - (i+1))
        else:
            return self.findKth(A, B[j+1:], k - (j+1))
            
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        num_len = len(nums1)+len(nums2)
        med = 0
        if (len(nums1)+len(nums2)) % 2 == 0:
            m1 = self.findKth(nums1, nums2, num_len//2)
            m2 = self.findKth(nums1, nums2, num_len//2 + 1)
            med = (m1+m2 )/2
        else:
            med = self.findKth(nums1, nums2, num_len//2 + 1)
        return med
        