class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        
        stack = []

        for n in num:
            while k and stack and int(n) < stack[-1]:
                stack.pop()
                k -= 1
            stack.append(int(n))
        
        while k:
            stack.pop()
            k -= 1

        res = ""
        for n in stack:
            if k:
                k -= 1
            elif n != 0 or res:
                res += str(n)
        if not res:
            return str(0)
        return res
