class Solution:
    def numDistinct(self, s: str, t: str) -> int:

        M, N = len(s), len(t)
        dp = [0] * (N+1)
        dp[N] = 1

        for i in range(M-1, -1, -1):
            curr = [0] * (N+1)
            curr[N] = 1
            for j in range(N-1, -1, -1):        
                curr[j] = dp[j]
                if s[i] == t[j]:
                    curr[j] += dp[j+1]

            dp = curr
        
        return dp[0]