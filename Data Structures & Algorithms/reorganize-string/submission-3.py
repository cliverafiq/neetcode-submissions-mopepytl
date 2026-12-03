import heapq
from collections import defaultdict, deque

class Solution:
    def reorganizeString(self, s: str) -> str:
        
        freq = defaultdict(int)

        for char in s:
            freq[char] += 1
        
        h = []

        for node in freq:
            h.append((-(freq[node]), node))
        
        heapq.heapify(h)
        halt = deque()
        sol = ""

        while h or halt:
            if halt and halt[0][1] != sol[-1]:
                amount, char = halt.popleft()
                heapq.heappush(h, (amount, char))
            elif not h and halt[0][1] == sol[-1]:
                return ""
            amount, char = heapq.heappop(h)
            sol += char
            if amount < -1:
                halt.append((amount + 1, char))  

        if halt:
            return ""
        return sol




