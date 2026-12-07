class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        l = 0
        r = len(heights) - 1
        best = 0

        while l < r:
            best = max(best, min(heights[r], heights[l]) * (r - l))
            if heights[r] > heights[l]:
                l += 1
            else:
                r -= 1
        
        return best