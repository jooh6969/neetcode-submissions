class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0
        right = len(nums) - 1
        while left < right:
            mid = (left + right) // 2
            # sorted
            if nums[left] <= nums[mid] <= nums[right]:
                return nums[left]
            elif nums[mid] > nums[right]:
                left = mid + 1
            else:
                right = mid
        return nums[left]