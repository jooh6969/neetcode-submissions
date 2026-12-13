class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        n = len(nums)
        memo = [-1] * n
        #dp(i) as the maximum value the subarry nums[i:]
        def dp(i):
            if i == n - 1:
                return nums[i]
            if memo[i] == -1:
                elem = nums[i]
                memo[i] = max(elem, elem + dp(i + 1))
            return memo[i]
        ans = -float('inf')
        for i in range(n):
            ans = max(ans, dp(i))
        return ans
