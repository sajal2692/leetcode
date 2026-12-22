class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:

        M, N = len(s1), len(s2)

        if M+N > len(s3): return False

        dp = [False] * (N+1)
        dp[N] = True

        for i in range(M, -1, -1):
            curr = [False] * (N+1)
            curr[N] = True
            for j in range(N, -1, -1):
                if i + j == len(s3):
                    curr[j] = ((i == M) and (j == N))
                    continue
                res = False
                if i < M and s1[i] == s3[i + j] and dp[j]:
                    res = True
                if j < N and s2[j] == s3[i + j] and curr[j+1]:
                    res = True
                curr[j] = res
            dp = curr
        
        return dp[0]