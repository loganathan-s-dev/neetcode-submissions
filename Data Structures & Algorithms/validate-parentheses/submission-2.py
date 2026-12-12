class Solution:
    def isValid(self, s: str) -> bool:
        brac = dict([('[',']'), ('{', '}'), ('(',')')])
        l = []
        for i in s:
            if i in brac:
                l.append(i)
            else:
                if l: 
                    ele = l.pop()
                    if brac[ele] != i:
                        return False
                else:
                    return False
        return True if len(l) == 0 else False

        

        