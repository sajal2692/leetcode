class Solution:
    def mincostTickets(self, days: List[int], costs: List[int]) -> int:
        pass_to_days = {
            0: 1,
            1: 7,
            2: 30
        }

        n = len(days)
        dp = [float("inf")] * (n+1)
        dp[n] = 0

        for i in range(n, -1, -1):
            for index, cost in enumerate(costs):
                d = pass_to_days[index]
                j = i
                while j < len(days) and days[j] <= days[i] + d - 1:
                    j += 1
                dp[i] = min(dp[i], cost+dp[j])
        
        return dp[0]