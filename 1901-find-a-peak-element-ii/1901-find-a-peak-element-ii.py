class Solution:
    def findPeakGrid(self, mat):
        m, n = len(mat), len(mat[0])

        left, right = 0, n - 1

        while left <= right:
            mid = (left + right) // 2

            max_row = 0
            for r in range(m):
                if mat[r][mid] > mat[max_row][mid]:
                    max_row = r

            left_val = mat[max_row][mid - 1] if mid > 0 else -1
            right_val = mat[max_row][mid + 1] if mid < n - 1 else -1

            if mat[max_row][mid] > left_val and mat[max_row][mid] > right_val:
                return [max_row, mid]
            elif left_val > mat[max_row][mid]:
                right = mid - 1
            else:
                left = mid + 1