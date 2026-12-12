class Solution:
    def longestPalindrome(self, s: str) -> str:
        res = ""
        resLen = 0
        def expand(l, r):
            while(l >= 0 and r < len(s) and s[l]==s[r]):
                l-=1
                r+=1
            return (r-l-1, s[l+1:r])

        for i in range(len(s)):
            oLen, odd = expand(i,i)
            eLen, even = expand(i, i+1)
            if oLen > resLen:
                res = odd
                resLen = oLen
            if eLen > resLen:
                res = even
                resLen = eLen

        return res


                