class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        # exclude the last house
        dp0 = 0
        dp1 = nums[0]
        for i in range(1,len(nums)-1):
            cur = max(dp1, dp0 + nums[i])
            dp0 = dp1
            dp1 = cur
        max1 = max(dp0, dp1)

        # exclude the first house
        dp0 = 0
        dp1 = nums[-1]
        for i in range(len(nums)-2, 0, -1):
            cur = max(dp1, dp0 + nums[i])
            dp0 = dp1
            dp1 = cur
        max2 = max(dp0, dp1)
        return max(max1, max2)