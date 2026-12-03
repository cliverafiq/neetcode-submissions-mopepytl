import heapq
from collections import deque, defaultdict

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        
        counts = defaultdict(int)
        for task in tasks:
            counts[task] += 1

        h = []
        cooldown = deque()

        for c in counts.values():
            h.append(-c)

        heapq.heapify(h)

        time = 0

        while h or cooldown:
            if cooldown and cooldown[0][0] == time:
                task = cooldown.popleft()
                heapq.heappush(h, task[1])
            if h:
                amount = heapq.heappop(h)
                if amount != -1:
                    cooldown.append((n + time + 1, amount + 1))
            time += 1
        
        return time


                

        