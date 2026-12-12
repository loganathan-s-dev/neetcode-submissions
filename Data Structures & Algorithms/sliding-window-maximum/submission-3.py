import heapq
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = []
        l = 0
        coupled_list = [(-val, i) for i, val in enumerate(nums)]  # negate for max-heap
        window_heap = coupled_list[:k-1]
        heapq.heapify(window_heap)
        for r in range(k-1, len(nums)):
            heapq.heappush(window_heap, coupled_list[r])
            max_val, max_index = window_heap[0]
            res += [-max_val]  # negate back
            if l == max_index:
                heapq.heappop(window_heap)
                
                while len(window_heap)>=1 and window_heap[0][1] <= l:
                    heapq.heappop(window_heap)
            l += 1
        return res