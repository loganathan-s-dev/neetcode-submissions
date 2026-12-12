class Solution:
    def isPalindrome(self, s: str) -> bool:

        s_list = [i.lower() for i in s if i.isalnum()]
        print(s_list)
        first = 0
        last = len(s_list) - 1
        while (first<last):
            if s_list[first].lower() == s_list[last].lower():
                first+=1
                last-=1
                continue
            else:
                return False
        else:
            return True