class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        
        mid = len(nums) // 2

        if len(nums) > 1:
            left = self.sortArray(nums[:mid])
            right = self.sortArray(nums[mid:])
            return self.merge(left, right)
        return nums



    
    def merge(self, left, right):
        lcount = 0
        rcount = 0
        result = []
        while lcount < len(left) and rcount < len(right):
            if left[lcount] <= right[rcount]:
                result.append(left[lcount])
                lcount += 1
            else:
                result.append(right[rcount])
                rcount += 1
        if lcount < len(left):
            result.extend(left[lcount:])
        elif rcount < len(right):
            result.extend(right[rcount:])
        return result
