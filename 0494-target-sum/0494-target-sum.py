class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        cache = {}
        def dfs(i, csum):
            if i == len(nums):
                return 1 if csum == target else 0
            if (i,csum) in cache:
                return cache[(i,csum)]
            cache[(i, csum)] = dfs(i+1, csum+nums[i]) + dfs(i+1, csum-nums[i])
            return cache[(i, csum)]
        return dfs(0,0)