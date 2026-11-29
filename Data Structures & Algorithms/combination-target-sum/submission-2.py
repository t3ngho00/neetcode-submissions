class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        dp = [[] for _ in range(target + 1)]
        dp[0] = [[]]
        candidates.sort()
        for c in candidates:
            for n in range(c, target + 1):
                for x in dp[n - c]:
                    dp[n].append(x + [c])
        return dp[target]