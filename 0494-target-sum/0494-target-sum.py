class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        dp = {0: 1}
        for n in nums:
            next_dp = defaultdict(int)
            for k,v in dp.items():
                next_dp[k+n] = next_dp[k+n] + v
                next_dp[k-n] = next_dp[k-n] + v
            dp = next_dp
        return dp[target]
