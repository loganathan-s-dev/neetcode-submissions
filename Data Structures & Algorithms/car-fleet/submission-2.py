import math
class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        n_cars = len(position)
        lane = [(position[i], speed[i]) for i in range(n_cars)]
        lane.sort(key = lambda x:x[0], reverse = True)
        iterations = []
        for i in lane:
            rem =(target - i[0]) / i[1]
            iterations.append(rem)
        stack = []
        fleet_ct = 0
        
        for i in iterations:
            if not stack:
                stack.append(i)
            if stack[-1] < i:
                stack = []
                fleet_ct += 1
                stack.append(i)
                
            
        return fleet_ct + 1 if stack else fleet_ct



        