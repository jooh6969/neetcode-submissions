class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        ans = 0
        for num in seen:
            if num - 1 in seen: # cannot be the start of a sequence
                continue
            tmp = 1
            next = num + 1
            while next in seen:
                tmp += 1
                next += 1
            ans = max(tmp, ans)
        return ans