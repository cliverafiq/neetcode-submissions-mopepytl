import heapq
import math

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        h = []
        for x, y in points:
            dist = math.sqrt((x**2) + (y**2))
            heapq.heappush(h, (-dist, [x, y]))
            if len(h) > k:
                heapq.heappop(h)
        return [point for _, point in h]