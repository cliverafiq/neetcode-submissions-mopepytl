from collections import defaultdict

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        total = 1
        res = [1] * len(nums)

        for i, num in enumerate(nums):
            res[i] = total
            total *= num
        
        total = 1
        for j in range(len(nums) - 1, -1, -1):
            res[j] = (total * res[j])
            total *= nums[j]

        return res
