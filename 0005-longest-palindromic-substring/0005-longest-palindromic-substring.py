class Solution:
    def longestPalindrome(self, s: str) -> str:
        resL, resR = 0, 0

        def expand(l, r, resL, resR):
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if r - l + 1 > resR - resL + 1:
                    resL = l
                    resR = r
                l -= 1
                r += 1
            return resL, resR
        
        for i in range(len(s)):
            resL, resR = expand(i, i, resL, resR)
            resL, resR = expand(i, i+1, resL, resR)
        return s[resL:resR+1]

        