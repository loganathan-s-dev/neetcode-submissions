class Solution:
    def calcEatingHours(self, piles, speed):
        hrs = 0
        for i in piles:
            hrs += -(-i//speed)
        return hrs
    
    def binarySearch(self, piles, target, l, r, minVal):
        if l > r:
            return minVal
        mid = (r+l)//2
        hrs_needed = self.calcEatingHours(piles, mid)
        
        if hrs_needed > target:
            return self.binarySearch(piles, target, mid+1, r, minVal)
        else:
            minVal = min(mid, minVal)
            return self.binarySearch(piles, target, l, mid-1, minVal)


    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        return self.binarySearch(piles, h, 1, max(piles), max(piles))

        