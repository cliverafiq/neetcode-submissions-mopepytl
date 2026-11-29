class Solution:
    def isValid(self, s: str) -> bool:
        
        if len(s) % 2 != 0 or len(s) < 2:
            return False
        
        bracket = {')':'(','}':'{',']':'['}
        stack = []

        for char in s:
            if char in bracket.keys():
                if not stack or stack[-1] != bracket[char]:
                    return False
                stack.pop()
            else:
                stack.append(char)
        
        if stack:
            return False
        return True
        