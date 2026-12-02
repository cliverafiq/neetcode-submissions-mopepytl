"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

import heapq

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        ends = []
        intervals.sort(key=lambda iv: iv.start)
        for iv in intervals:
            if ends and ends[0] <= iv.start:
                heapq.heappop(ends)
            heapq.heappush(ends, iv.end)
        return len(ends)