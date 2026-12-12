class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l, r = 0, 0
        res = 0
        max_f = 0
        count_map = {}
        while(r<len(s)):
            if s[r] not in count_map:
                count_map[s[r]] = 1
            else:
                count_map[s[r]] += 1
            max_f = max(count_map.values())
            window_length = r-l+1
            if window_length-max_f > k:
                count_map[s[l]] -= 1
                l+=1
            res = max(res, r-l+1)
            r+=1
        return res