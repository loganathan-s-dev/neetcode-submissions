class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t:
            return ""

        need = {}
        for c in t:
            need[c] = need.get(c, 0) + 1

        missing = len(t)
        l = 0
        best_l, best_len = 0, float('inf')
        window = {}

        for r, c in enumerate(s):
            if c in need:
                if window.get(c, 0) < need[c]:
                    missing -= 1
                window[c] = window.get(c, 0) + 1

            while missing == 0:
                if r - l + 1 < best_len:
                    best_len = r - l + 1
                    best_l = l
                left_c = s[l]
                if left_c in need:
                    window[left_c] -= 1
                    if window[left_c] < need[left_c]:
                        missing += 1
                l += 1

        return "" if best_len == float('inf') else s[best_l:best_l + best_len]