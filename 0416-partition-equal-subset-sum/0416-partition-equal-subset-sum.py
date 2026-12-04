class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums)%2!=0: return False
        target = sum(nums)//2
        dp = {0}
        for n in nums:
            new = set()
            for s in dp:
                if n+s == target: return True
                new.add(n+s)
            dp.update(new)
        if target in dp: return True
        return False