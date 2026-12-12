class Solution:
    def trap(self, height: List[int]) -> int:
        max_height_map = {}
        so_far_max = float('-inf')
        for i, val in enumerate(height):
            left_max = so_far_max
            so_far_max = max(so_far_max, val)
            max_height_map[i] = [left_max, 0]
        so_far_max = float('-inf')
        for i in range(len(height)-1, -1, -1):
            right_max = so_far_max
            so_far_max = max(right_max, height[i])
            max_height_map[i][1] = right_max
        area = 0 
        for i, val in enumerate(height):
            i_area = min(max_height_map[i]) - val
            area +=  max(i_area, 0)
        return area  





        
        