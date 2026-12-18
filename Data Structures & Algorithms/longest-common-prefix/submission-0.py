class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs: return ""

        longest = strs[0]
        for string in strs:
            end = 0
            while end < len(longest) and end < len(string) and string[end] == longest[end]:
                end += 1
            longest = string[:end]
        
        return longest


