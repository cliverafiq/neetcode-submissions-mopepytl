
class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        
        overlap = []
        intervals = sorted(intervals, key=lambda x: x[0])

        for interval in intervals:
            if overlap and overlap[-1][1] >= interval[0]:
                overlap[-1][1] = max(overlap[-1][1], interval[1])
            else:
                overlap.append([interval[0], interval[1]])
            
        
        return overlap