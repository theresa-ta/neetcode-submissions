class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows = len(matrix)
        cols = len(matrix[0])

        l, r = 0, rows * cols - 1

        while l <= r:
            m = l + (r - l) // 2

            row = m // cols
            col = m % cols
            val = matrix[row][col]

            if val == target:
                return True
            elif val < target:
                l = m + 1
            else:
                r = m - 1

        return False