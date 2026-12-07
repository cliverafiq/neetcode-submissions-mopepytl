class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        j = 0
        for x, num in enumerate(nums):
            if num == 0:
                if j == 0:
                    j = x + 1
                for i in range(j, len(nums), 1):
                    if nums[i] != 0:
                        temp = nums[i]
                        nums[i] = 0
                        nums[x] = temp
                        j = i+1
                        break
                    if i == len(nums) - 1:
                        return nums
        
        return nums