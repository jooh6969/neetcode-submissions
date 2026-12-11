class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        ans = []
        path = []
        def backtrack():
            if len(path) == len(nums):
                ans.append(path.copy())
                return
            # each element, i either add it now, or defer adding it for later
            # only skip those that are already in the path, to prevent duplicates
            for i in range(len(nums)):
                if nums[i] in path:
                    continue
                path.append(nums[i])
                backtrack()
                path.pop()
        backtrack()
        return ans