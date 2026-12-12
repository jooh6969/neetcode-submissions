class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        memo = {}
        # dp(start, end) returns me the number of ways to decode a s[start:end]
        def dp(start, end):
            if start == n:
                return 1
            digit = int(s[start])
            if digit == 0:
                return 0
            if (start, end) not in memo:
                total = 0
                total += dp(start + 1, end)
                if start + 1 < n and int(s[start: start + 2]) <= 26:
                    total += dp(start + 2, end)
                memo[(start, end)] = total
            return memo[(start, end)]
        return dp(0, n)
