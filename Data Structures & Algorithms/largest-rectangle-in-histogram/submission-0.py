class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        heightSet = sorted(set(heights))
        res = 0
        for comparable in heightSet:
            maxConsecutive = 0
            curConsecutive = 0
            for height in heights:
                if height >= comparable:
                    curConsecutive += 1
                    maxConsecutive = max(maxConsecutive, curConsecutive)
                else:
                    curConsecutive = 0
            res = max(res, maxConsecutive * comparable)
        
        return res
