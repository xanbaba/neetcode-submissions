class Solution:


    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        upper_bound = max(piles)
        res = 1
        l, r = 1, upper_bound
        while l <= r:
            m = (l + r) // 2

            print(f"l: {l} ; r: {r} ; m: {m} ;")

            hours = 0
            for pile in piles:
                hours += pile // m
                if pile % m != 0:
                    hours += 1
            
            print(f"hours: {hours}")

            if hours <= h:
                res = m
                r = m - 1
            elif hours > h:
                l = m + 1
        
        print("return res")
        return res




