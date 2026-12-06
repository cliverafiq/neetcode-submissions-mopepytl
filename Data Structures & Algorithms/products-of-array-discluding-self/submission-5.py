from collections import defaultdict

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        total = 1
        products = defaultdict(list)

        for i, num in enumerate(nums):
            products[i].append(total)
            total *= num
        
        total = 1
        for j in range(len(nums) - 1, -1, -1):
            products[j].append(total)
            total *= nums[j]
        
        res = []
        for f, b in products.values():
            res.append(f * b)

        return res
