class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2 != 0:
            return False
        target = sum(nums)//2
        cache = {}
        
        def dfs(i, csum):
            if csum == target:
                return True
            if i == len(nums) or csum > target:
                return False
            if (i,csum) in cache:
                return cache[(i,csum)]
            cache[(i,csum)] = dfs(i+1, csum+nums[i]) or dfs(i+1, csum)
            return cache[(i,csum)]
        
        return dfs(0,0)
        