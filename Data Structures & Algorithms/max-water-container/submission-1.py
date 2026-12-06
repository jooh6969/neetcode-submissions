class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        height = min(heights[left], heights[right])
        area = height * (right - left)
        while left < right:
            if heights[left] > heights[right]:
                right -= 1
            else:
                left += 1
            curr_height = min(heights[left], heights[right])
            curr_area = curr_height * (right - left)
            area = max(area, curr_area)
        return area
