class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 0
        res = 0
        for i in range(1,len(prices)):
            r = i
            if prices[r] - prices[l] >= 1:
                res = max(res, prices[r]-prices[l])
            if prices[i] < prices[l]:
                l = i
        return res

    
        