class Solution:
    def partition(self, s: str) -> List[List[str]]:
        n = len(s)
        def isPalindrome(s):
            return s == s[::-1]
        ans = []
        path = []
        def backtrack(start):
            if start == n:
                ans.append(path.copy())
                return
            for end in range(start + 1, n + 1):
                substring = s[start:end]
                if isPalindrome(substring):
                    path.append(substring)
                    # use the next character that's not selected, no duplicates
                    backtrack(end)
                    path.pop()
        backtrack(0)
        return ans
