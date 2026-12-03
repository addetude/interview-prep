class Solution(object):
    def maxProfit(self, prices):
        n = len(prices)
        maxx = 0
        if n == 1:
            return maxx

        l = 0
        r = 1

        while r < n:
            if prices[l] > prices[r]:
                l = r
                r = l + 1

            else:
                maxx = max(maxx, prices[r] - prices[l])
                r += 1

        return maxx

        