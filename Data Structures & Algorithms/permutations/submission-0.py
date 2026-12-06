class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:

        res = []

        def helper(arr, remains):
            if not remains:
                res.append(arr)
            for i, num in enumerate(remains):
                helper(arr + [num], remains[:i] + remains[i+1:])
        
        helper([], nums)
        return res