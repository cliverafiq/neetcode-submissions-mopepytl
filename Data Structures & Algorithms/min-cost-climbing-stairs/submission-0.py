class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        
        best = [0] * (len(cost) + 1)

        for i, step in enumerate(cost):
            if i == 0:
                best[i] = step
            elif i == 1:
                best[i] = step
            else:
                best[i] = min(best[i-1] + step, best[i-2] + step)
        
        return min(best[i], best[i-1])