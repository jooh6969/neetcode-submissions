class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])
        top = 0
        bottom = m - 1
        # top refers to the row we are looking at
        while top < bottom:
            center = (top + bottom) // 2
            if matrix[center][n - 1] < target:
                top = center + 1
            else:
                bottom = center
        left = 0
        right = n - 1
        # with 1 loop, center may not be initialised
        # use top to be safe here
        while left <= right:
            mid = (left + right) // 2
            if matrix[top][mid] == target:
                return True
            elif matrix[top][mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return False