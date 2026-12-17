class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if len(intervals) == 1:
            return intervals
        intervals.sort(key=lambda x:x[0])
        res = [intervals[0]]
        for start, end in intervals[1:]:
            prevStart, prevEnd = res[-1][0], res[-1][1]
            if prevStart<=start and end<=prevEnd:
                continue
            if start <= prevEnd <= end:
                res[-1][1] = end
            else:
                res.append([start,end])
        return res
            
