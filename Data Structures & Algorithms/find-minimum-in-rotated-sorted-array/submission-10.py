class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0
        right = len(nums) - 1
        while left < right:
            mid = (left + right) // 2
            # sorted
            if nums[left] <= nums[mid] <= nums[right]:
                return nums[left]
            elif nums[left] > nums[mid]:
                right = mid
            else:
                left = mid + 1
        return nums[left]