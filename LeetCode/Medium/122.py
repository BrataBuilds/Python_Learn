"""You are given an integer array prices where prices[i] is the price of a given stock on the ith day.
On each day, you may decide to buy and/or sell the stock. You can only hold at most one share of the stock at any time. 
However, you can sell and buy the stock multiple times on the same day, ensuring you never hold more than one share of the stock.
Find and return the maximum profit you can achieve."""
class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        profit = 0
        max_profit = 0
        buy = 0
        sell = 0
        while (buy <= sell and sell < len(prices)):
            if sell > 0 and prices[sell] < prices[sell-1]:
                buy = sell
                profit += max_profit
                max_profit = 0
            max_profit = max(max_profit, prices[sell]-prices[buy])
            sell+=1
        profit += max_profit
        return profit 
print(Solution().maxProfit([1,2,3,4,5]))