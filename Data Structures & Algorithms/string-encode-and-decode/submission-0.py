class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += str(len(s)) + "#" + s
        
        return res

    def decode(self, s: str) -> List[str]:
        i = 0
        start = 0

        result = []
        while i < len(s):
            while s[i] != "#":
                i += 1
            length = int(s[start:i])
            result.append(s[i+1:i+1+length])

            start = i + length + 1
            i = start
        
        return result
            
                