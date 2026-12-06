class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        
        lo = max(weights)
        hi = sum(weights)

        while lo < hi:
            cap = lo + (hi - lo)//2
            load = 0
            needed = 1
            for weight in weights:
                if load + weight > cap:
                    load = 0
                    needed += 1
                load += weight
            
            if needed > days:
                lo = cap + 1
            else:
                hi = cap
        
        return lo

                