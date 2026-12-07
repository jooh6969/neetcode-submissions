class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # use a fixed sliding window, and compare whether any hashmap of s2 == that of s1
        # the window in s2 is the same as in s1, if not return false
        if len(s2) < len(s1):
            return False
        s1_ctr = Counter(s1)
        seen = {}
        for i in range(len(s1)):
            c = s2[i]
            seen[c] = seen.get(c, 0) + 1
        if seen == s1_ctr:
            return True
        for i in range(1, len(s2) - len(s1) + 1):
            prev = s2[i - 1]
            seen[prev] -= 1
            if seen[prev] == 0:
                del seen[prev]
            next_char = s2[i + len(s1) - 1]
            seen[next_char] = seen.get(next_char, 0) + 1
            if seen == s1_ctr:
                return True
        return False