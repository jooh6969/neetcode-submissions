class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, num in enumerate(nums):
            seen[num] = i
        for j, num in enumerate(nums):
            compliment = target - num
            if compliment in seen:
                i = seen[compliment]
                if i == j:
                    continue
                elif i < j:
                    return [i, j]
                else:
                    return [j, i]
        