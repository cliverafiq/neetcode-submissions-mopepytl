from collections import defaultdict

class Solution:
    def rob(self, nums: List[int]) -> int:
        
        best = [0] * len(nums)

        for i, num in enumerate(nums):
            if i == 0:
                best[i] = num
            elif i == 1:
                best[i] = max(best[0], num)
            else:
                best[i] = max(best[i-1], num + best[i-2])
        
        return max(best)