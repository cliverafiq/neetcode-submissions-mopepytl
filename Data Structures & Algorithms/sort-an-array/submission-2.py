import random

class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        
        if len(nums) <= 1:
            return nums
        pivot = random.choice(nums)
        left = []
        right = []
        equal = []
        for num in nums:
            if num < pivot:
                left.append(num)
        for num in nums:
            if num == pivot:
                equal.append(num)
        for num in nums:
            if num > pivot:
                right.append(num)
        return self.sortArray(left) + equal + self.sortArray(right)
