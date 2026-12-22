class Solution:
    def shortestCommonSupersequence(self, str1: str, str2: str) -> str:
        
        M, N = len(str1), len(str2)

        dp = [str2[j:] for j in range(N+1)]

        for i in range(M-1, -1, -1):
            curr = [""] * (N+1)
            curr[N] = str1[i:]
            for j in range(N-1, -1, -1):
                if str1[i] == str2[j]:
                    curr[j] = str1[i] + dp[j+1]
                    continue
                res1 = str1[i] + dp[j]
                res2 = str2[j] + curr[j+1]
                if len(res1) < len(res2):
                    curr[j] = res1
                else:
                    curr[j] = res2
            dp = curr
            
        return dp[0]