class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        right = 0
        max_len = 0
        seen = {}
        while right < len(s):
            curr_char = s[right]
            seen[curr_char] = seen.get(curr_char, 0) + 1
            max_freq = max(seen.values())
            curr_len = right - left + 1
            while curr_len - max_freq > k:
                left_char = s[left]
                seen[left_char] -= 1
                if seen[left_char] == 0:
                    del seen[left_char]
                left += 1
                curr_len -= 1
                max_freq = max(seen.values())
            max_len = max(max_len, curr_len)
            right += 1
        return max_len

                

            
            