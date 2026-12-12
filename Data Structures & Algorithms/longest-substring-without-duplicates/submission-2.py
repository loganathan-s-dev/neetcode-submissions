class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0
        temp = set()
        l = 0
        for i, val in enumerate(s):
            if val not in temp:
                temp.add(val)
            else:
                res = max(res, len(temp))
                while (val in temp):
                    temp.remove(s[l])
                    l+=1
                temp.add(val)
        return max(res, len(temp))
        