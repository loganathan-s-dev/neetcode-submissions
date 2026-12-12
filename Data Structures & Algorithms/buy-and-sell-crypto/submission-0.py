class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        so_far_max = float('-inf')
        for i in range(len(prices)-1, -1, -1):
            val = prices[i]
            max_profit = max(max_profit, so_far_max-val)
            so_far_max = max(so_far_max, val)
        return max_profit
        





        
        
        