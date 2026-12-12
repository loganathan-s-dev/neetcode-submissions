class MedianFinder:

    def __init__(self):
        self.minheap = []
        self.maxheap = []

    def totalLen(self):
        return len(self.minheap) + len(self.maxheap)
        
    def addNum(self, num: int) -> None:
        heapq.heappush(self.maxheap, -num)
        while(len(self.maxheap) - len(self.minheap) > 1):
            poped = -heapq.heappop(self.maxheap)
            heapq.heappush(self.minheap, poped)
        if self.minheap and self.minheap[0] < -self.maxheap[0]:
            maxpoped = -heapq.heappop(self.maxheap)
            minpoped = heapq.heappop(self.minheap)
            heapq.heappush(self.maxheap, -minpoped)
            heapq.heappush(self.minheap, maxpoped)

        

    def findMedian(self) -> float:
        total_len = self.totalLen()
        if total_len % 2 == 0:
            m1 = -self.maxheap[0]
            m2 = self.minheap[0]
            median = (m1+m2) / 2
        else:
            median = -self.maxheap[0]

        return median

    def kthEle(self, k):
        idx = 0
        temp = []
        while idx < k:
            temp.append(heapq.heappop(self.heap))
            idx+=1
        kth = heapq.heappop(self.heap)
        temp.append(kth)


        for i in temp:
            heapq.heappush(self.heap, i)

        return kth






        