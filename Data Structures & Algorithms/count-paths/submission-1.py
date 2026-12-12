class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        memo = {}
        # dp(x, y) returns me the number of ways i can get from (x, y) to (m-1, n-1)
        # x is the row, y is the column
        def dp(x, y):
            if x >= m or y >= n:
                return 0
            # do nothing, so 1 way to get there
            if x == m - 1 and y == n - 1:
                return 1
            if (x, y) not in memo:
                total = dp(x + 1, y) + dp(x, y + 1)
                memo[(x, y)] = total
            return memo[(x, y)]
        return dp(0, 0)
