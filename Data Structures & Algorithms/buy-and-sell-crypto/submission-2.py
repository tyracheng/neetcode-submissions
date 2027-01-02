class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit = 0
        min_ = float('inf')

        for i in range(len(prices)):
            if prices[i] < min_:
                min_ = prices[i]
            if prices[i] - min_ > maxProfit:
                maxProfit = prices[i] - min_
        
        return maxProfit
