class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        ans = []
        path = []
        def backtrack(start, currSum):
            if currSum == target:
                ans.append(path.copy())
                return
            if currSum > target:
                return
            for i in range(start, len(nums)):
                path.append(nums[i])
                backtrack(i, currSum + nums[i])
                path.pop()
        backtrack(0, 0)
        return ans
            