class Solution:
    def jump(self, nums: List[int]) -> int:
        # dp solution, can't get it to be constant space
        n = len(nums)
        memo = [-1] * n
        # dp(start) returns the minimum jumps from start to end
        def dp(start):
            if start >= n - 1:
                return 0
            if memo[start] == -1:
                jumps = nums[start]
                ans = float('inf')
                for i in range(1, jumps + 1):
                    ans = min(ans, 1 + dp(start + i))
                memo[start] = ans
            return memo[start]
        return dp(0)