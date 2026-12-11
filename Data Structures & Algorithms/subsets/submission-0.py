class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        ans = []
        path = []
        def backtrack(i):
            if i == len(nums):
                ans.append(path.copy())
                return
            # include the element
            path.append(nums[i])
            backtrack(i + 1)
            path.pop()
            # dont include the element
            backtrack(i + 1)
        backtrack(0)
        return ans