class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) == 1:
            return 0

        l, r, cur, best = 0, 1, 0, 0

        while l != r:
            cur = prices[r] - prices[l]
            best = max(best, cur)

            if r + 1 == len(prices):
                l += 1
                continue

            if cur < 0:
                l += 1
            else:
                r += 1
            
            if l == r:
                r += 1
        
        return best