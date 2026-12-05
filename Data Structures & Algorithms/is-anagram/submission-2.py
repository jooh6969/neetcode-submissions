class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_seen = Counter(s)
        t_seen = Counter(t)
        return s_seen == t_seen