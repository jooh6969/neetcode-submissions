class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        memo = [-1] * n
        memo[n - 1] = cost[-1]
        memo[n - 2] = cost[-2]
        def helper(idx, memo):
            if idx >= n:
                return 0
            if memo[idx] == -1:
                memo[idx] =  cost[idx] + min(helper(idx + 1, memo), helper(idx + 2, memo))
            return memo[idx]
        return min(helper(0, memo), helper(1, memo))