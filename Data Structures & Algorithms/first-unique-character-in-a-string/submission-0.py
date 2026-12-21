class Solution:
    def firstUniqChar(self, s: str) -> int:
        seen_chars = set()

        for i, char in enumerate(s):
            if char in seen_chars:
                return i
            else:
                seen_chars.add(s)
        
        return -1