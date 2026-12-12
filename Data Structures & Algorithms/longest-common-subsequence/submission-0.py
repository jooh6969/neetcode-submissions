class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        n = len(text1)
        m = len(text2)
        memo = {}
        # dp(i, j) returns the longest common substr of text1[i:] and text2[j:]
        def dp(i, j):
            if i == n or j == m:
                return 0
            if (i, j) not in memo:
                char1 = text1[i]
                char2 = text2[j]
                if char1 == char2:
                    length = 1 + dp(i + 1, j + 1)
                else:
                    length = max(dp(i + 1, j), dp(i, j + 1))
                memo[(i, j)] = length
            return memo[(i, j)]
        return dp(0, 0)

