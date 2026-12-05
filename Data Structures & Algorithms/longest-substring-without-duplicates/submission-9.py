class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        l = 0
        best = 0
        seen = {}
        
        for r, char in enumerate(s):
            if char in seen:
                l = max(seen[char] + 1, l)
            seen[char] = r
            best = max(best, r - l + 1)
        return best
