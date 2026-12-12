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
        for i in iterations:
            if not stack or stack[-1] < i:
                stack.append(i)
                
            
        return len(stack)



        