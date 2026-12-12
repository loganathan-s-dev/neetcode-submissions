class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for i in strs:
            res += f"{len(i)}#{i}"
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        while(s != ""):
            inter = s.split("#", maxsplit=1)
            res += [inter[1][:int(inter[0])]]
            s = inter[1][int(inter[0]):]
        return res
        
