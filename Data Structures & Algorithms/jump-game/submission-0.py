class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n = len(nums)
        memo = [-1] * n
        # dp(start) returns if it's possible to reach end from start
        def dp(start):
            if start == n - 1:
                return True
            if memo[start] == -1:
                jumps = nums[start]
                ans = False
                for i in range(1, jumps + 1):
                    if dp(start + i):
                        ans = True
                        break
                memo[start] =  ans
            return memo[start]
        return dp(0) 