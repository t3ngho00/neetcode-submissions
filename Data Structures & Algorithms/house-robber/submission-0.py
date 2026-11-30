class Solution:
    def rob(self, nums: List[int]) -> int:
        dp0 = 0
        dp1 = nums[0]
        for i in range(1,len(nums)):
            cur = max(dp1, dp0 + nums[i])
            dp0 = dp1
            dp1 = cur
        return max(dp0, dp1)