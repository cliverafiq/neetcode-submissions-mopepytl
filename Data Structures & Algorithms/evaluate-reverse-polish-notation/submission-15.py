class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        stack = []

        for char in tokens:
            if char == '+':
                s2 = int(stack.pop())
                s1 = int(stack.pop())
                stack.append(s1+s2)
            elif char == '-':
                s2 = int(stack.pop())
                s1 = int(stack.pop())
                stack.append(s1-s2)
            elif char == '*':
                s2 = int(stack.pop())
                s1 = int(stack.pop())
                stack.append(s1*s2)
            elif char == '/':
                s2 = int(stack.pop())
                s1 = int(stack.pop())
                stack.append(int(s1/s2))
            else:
                stack.append(int(char))
        return stack.pop()

                    
