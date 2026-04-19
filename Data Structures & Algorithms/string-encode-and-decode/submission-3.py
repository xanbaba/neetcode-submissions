class Solution:

    def encode(self, strs: List[str]) -> str:
        res = "["
        for i, s in enumerate(strs):
            res += f'"{s}", '
        
        return res

    def decode(self, s: str) -> List[str]:
        strs = []
        adding = False
        for c in s:
            if c == '"':
                if adding == False:
                    strs.append("")
                    adding = True
                else:
                    adding = False
            elif adding:
                strs[-1] += c
        
        return strs
