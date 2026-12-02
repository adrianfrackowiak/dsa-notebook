class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        buy = 0
        sell = 1
        max_p = 0

        while sell < len(prices):
            if prices[sell] > prices[buy]:
                profit = prices[sell] - prices[buy]
                max_p = max(max_p, profit)
            else:
                buy = sell

            sell += 1

        return max_p
