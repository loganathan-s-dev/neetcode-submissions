class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:  
        if len(s1) > len(s2):
            return False
        big_str = s1 if len(s1) >= len(s2) else s2
        small_str = s1 if len(s1) < len(s2) else s2
        l, r = 0, len(small_str)-1
        small_str_map = {}
        for i in small_str:
            small_str_map[i] = small_str_map.get(i, 0)+1
        print(small_str_map)
        check_map = {}
        for i in range(len(small_str)-1):
            check_map[big_str[i]] = check_map.get(big_str[i], 0)+1
        while(r < len(big_str)):
            check_map[big_str[r]] = check_map.get(big_str[r], 0)+1
            print(check_map)
            if check_map == small_str_map:
                return True
            check_map[big_str[l]] -= 1
            if check_map[big_str[l]] ==0:
                check_map.pop(big_str[l])
            l+=1
            r+=1

        return False
        