class Solution:
    def isValid(self, s: str) -> bool:
        
        brackets = { "}" : "{", ")" : "(", "]" : "["}
        stack = []

        for char in s:
            if char in brackets:
                if stack and brackets[char] == stack[-1]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(char)
        
        if stack:
            return False
        return True