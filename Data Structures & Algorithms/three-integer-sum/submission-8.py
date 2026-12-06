class Solution:
    # idea is to sort, and convert each num into target, for a 2sum approach
    # run 2 pointers, add a solution, and then move the pointers, continuously skipping elements till we don't have duplicates
    # otherwise if the values are > or < than the garget then we move the right and left pointers respectively
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        print(nums)
        n = len(nums)
        ans = []
        prev = (10 ** 5 + 1)
        for i, num in enumerate(nums):
            if num == prev:
                continue
            prev = num
            left = i + 1
            right = n - 1
            target = -num
            while left < right:
                sum = nums[left] + nums[right]
                if sum == target:
                    ans.append([num, nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1
                elif sum > target:
                    right -= 1
                else:
                    left += 1
        return ans
                
        