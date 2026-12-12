class Solution:
    def climbStairs(self, n: int) -> int:
        memo = [-1] * (n + 1)
        memo[0] = 1
        memo[1] = 1
        def helper(n, memo):
            if memo[n] == -1:
                memo[n] = helper(n - 1, memo) + helper(n - 2, memo)
            return memo[n]
        return helper(n, memo)
        