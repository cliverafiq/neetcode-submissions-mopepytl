import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        lo = 1
        hi = max(piles)

        while lo < hi:
            k = lo + (hi - lo)//2
            total = 0
            for pile in piles:
                total += math.ceil(pile / k)
                if total > h:
                    break
            
            if total <= h:
                hi = k
            else:
                lo = k + 1
        
        return lo