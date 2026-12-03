class Solution(object):
    def maxProfit(self, prices):
        
        best = 0
        min_price = prices[0]

        for price in prices:
            min_price = min(min_price, price)
            best = max(price-min_price,best)

        return best


        