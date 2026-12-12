class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return 1
        memo = {}
        # dp(i, prev) returns the maximum increasing subsequence from nums[i: n]
        def dp(idx, prev):
            if idx == n:
                return 0
            if (idx, prev) not in memo:
                curr = nums[idx]
                if curr <= prev:
                    ans = dp(idx + 1, prev)
                else:
                    ans = max(dp(idx + 1, prev), 1 + dp(idx + 1, curr))
                memo[(idx, prev)] = ans
            return memo[(idx, prev)]
        return dp(0, -float('inf'))

            
