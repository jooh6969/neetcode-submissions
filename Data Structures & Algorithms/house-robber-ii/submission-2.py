class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums) - 1
        if n == 0:
            return nums[0]
        memoFirst = [-1] * n
        memoSecond = [-1] * n
        memoFirst[n - 1] = nums[-2] # without the last house
        memoSecond[n - 1] = nums[-1] # without the first house
        def helper(idx, houses, memo):
            if idx >= n:
                return 0
            if memo[idx] == -1:
                memo[idx] = max(
                    helper(idx + 1, houses, memo),
                    houses[idx] + helper(idx + 2, houses, memo)
                )
            return memo[idx]
        return max(
            helper(0, nums[:n], memoFirst),
            helper(0, nums[1:], memoSecond)
        )