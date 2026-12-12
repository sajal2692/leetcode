class Solution:
    def findMaxForm(self, strs: List[str], m: int, n: int) -> int:
        
        dp = defaultdict(int)
        M, N = m,n 

        for s in strs:
            mCnt = s.count("0")
            nCnt = s.count("1")

            for m in range(M, mCnt - 1, -1):
                for n in range(N, nCnt - 1, -1):
                    dp[(m,n)] = max(dp[(m,n)], 1 + dp[(m-mCnt, n-nCnt)])
        
        return dp[(M,N)]