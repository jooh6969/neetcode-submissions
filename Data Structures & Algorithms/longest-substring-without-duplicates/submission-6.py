class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        right = 0
        seen = {}
        max_len = 0
        while right < len(s):
            c = s[right]
            while c in seen:
                left_char = s[left]
                seen[left_char] -= 1
                if seen[left_char] == 0:
                    del seen[left_char]
                left += 1
            seen[c] = seen.get(c, 0) + 1
            max_len = max(max_len, right - left + 1)
            right += 1
        return max_len

