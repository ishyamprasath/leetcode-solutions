class Solution:
    def maxProfit(self, arr, k):
        hold = -arr[0]
        cash = 0
        for p in arr[1:]:
            cash = max(cash, hold + p - k)
            hold = max(hold, cash - p)
        return cash
