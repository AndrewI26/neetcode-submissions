def is_match(freq_s, freq_t):
    for char, freq in freq_t.items():
        if freq_s.get(char, float("-inf")) < freq:
            return False
    return True

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        t_freq = {}
        for char in t:
            if char in t_freq:
                t_freq[char] += 1
            else:
                t_freq[char] = 1
        
        l = 0
        curr_freq = {}
        shortest_match = ""

        required = len(t_freq)
        formed = 0

        for end in range(len(s)):
            char = s[end]
            curr_freq[s[end]] = curr_freq.get(s[end], 0) + 1

            if s[end] in t_freq and curr_freq[char] == t_freq[char]:
                formed += 1
            

            while formed == required and l <= end:
                if len(shortest_match) == 0 or end - l + 1 < len(shortest_match):
                    shortest_match = s[l:end+1] 

                left_char = s[l]
                if left_char in t_freq and curr_freq[left_char] == t_freq[left_char]:
                    formed -= 1

                curr_freq[left_char] -= 1
                l += 1

        return shortest_match