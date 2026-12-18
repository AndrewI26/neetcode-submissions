class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        buy = 0

        while buy < len(prices) - 1:
            sell = buy
            while sell + 1 < len(prices) and prices[sell + 1] > prices[sell]:
                sell += 1
            
            profit += prices[sell] - prices[buy]
            buy = sell + 1
        
        return profit

        