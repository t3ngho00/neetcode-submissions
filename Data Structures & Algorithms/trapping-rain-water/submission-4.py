class Solution:
    def trap(self, height: list[int]) -> int:
        left = 0
        res = 0
        maxA = {len(height) - 1}
        curMax = height[-1]
        for i in range(len(height) - 2, -1, -1):
            if height[i] >= curMax:
                curMax = height[i]
                maxA.add(i)

        for right in range(1, len(height)):
            if height[right] == 0:
                continue
            if height[left] <= height[right] or right in maxA:
                res += self.helper(height[left:right + 1])
                left = right
        return res

    def helper(self, heights: list[int]):
        res = (len(heights) - 2) * min(heights[0], heights[-1])
        for h in heights[1:-1]:
            res -= h
        return res