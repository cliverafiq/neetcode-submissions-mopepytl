class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        
        lo = max(nums)
        hi = sum(nums)

        while lo < hi:
            cap = lo + (hi - lo)//2
            pieces = 1
            curr = 0
            for num in nums:
                if curr + num <= cap:
                    curr += num
                else:
                    pieces += 1
                    curr = num
            
            if pieces <= k:
                hi = cap
            else:
                lo = cap + 1
        return lo