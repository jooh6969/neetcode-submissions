class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        memo = [-1] * n
        memo[n - 1] = nums[-1]
        def helper(idx, memo):
            if idx >= n:
                return 0
            if memo[idx] == -1:
                memo[idx] = max(
                    nums[idx] + helper(idx + 2, memo),
                    helper(idx + 1, memo)
                )
            return memo[idx]
        return helper(0, memo)
