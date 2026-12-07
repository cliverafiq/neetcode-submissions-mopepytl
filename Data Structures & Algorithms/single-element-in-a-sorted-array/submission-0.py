class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        
        lo = 0
        hi = len(nums) - 1
        while lo < hi:
            mid = lo + (hi - lo)//2
            if mid%2 != 0:
                mid -= 1
            if nums[mid] != nums[mid+1]:
                hi = mid
            else:
                lo = mid + 2
        
        return nums[lo]