class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        res = []

        def generate(curr, open, close):
            if len(curr) == 2 * n:
                res.append(curr)
            
            if open < n:
                new = curr + "("
                generate(new, open + 1, close)
            if close < open:
                new = curr + ")"
                generate(new, open, close + 1)
        
        generate("", 0, 0)
        return res