class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        
        if not nums:
            return 0

        end = [0] * len(nums)
        for i, num in enumerate(nums):
            if i == 0:
                end[i] = num
            else:
                end[i] = max(end[i-1] + num, num)            
        
        return max(end)