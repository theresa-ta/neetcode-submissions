class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        best = 0 

        for r in range(1, len(prices)):
            if prices[l] > prices[r]:
                l = r

            else:
                value = prices[r] - prices[l]
                best = max(best, value)

        return best