class Solution:
    def suggestedProducts(self, products: List[str], searchWord: str) -> List[List[str]]:
        
        lo = 0
        hi = len(products) - 1
        res = []
        products.sort()

        for i, char in enumerate(searchWord):
            while lo <= hi and (len(products[lo]) <= i or products[lo][i] != char):
                lo += 1
            while lo <= hi and (len(products[hi]) <= i or products[hi][i] != char):
                hi -= 1
            if lo > hi:
                res.append([])
            else:
                res.append(products[lo:(min(hi+1, lo+3))])
        
        return res
