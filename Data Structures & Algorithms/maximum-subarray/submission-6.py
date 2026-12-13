class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # lol i dont really know what this is doing but ok
        curr = nums[-1]
        ans = curr
        for i in range(len(nums) - 2, -1, -1):
            curr = max(nums[i], nums[i] + curr)
            ans = max(ans, curr)
        return ans