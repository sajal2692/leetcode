class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        
        M, N = len(word1), len(word2)
        
        dp = [N-j for j in range(N+1)]

        for i in range(M-1, -1, -1):
            curr = [0] * (N+1)
            curr[N] = M-i
            for j in range(N-1, -1, -1):
                if word1[i] == word2[j]:
                    curr[j] = dp[j+1]
                else:
                    curr[j] = min(
                        1 + curr[j+1],
                        1 + dp[j],
                        1 + dp[j+1]
                    )
            dp = curr
        
        return dp[0]
