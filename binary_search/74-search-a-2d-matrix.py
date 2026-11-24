class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        m, n = len(matrix), len(matrix[0])

        def search_rec(lo: int, hi: int) -> bool:
            if lo > hi:
                return False

            mid = (lo + hi) // 2
            # map to row and col
            r, c = mid // n, mid % n

            if matrix[r][c] == target:
                return True
            elif matrix[r][c] > target:
                return search_rec(lo, mid - 1)
            else:
                return search_rec(mid + 1, hi)

        return search_rec(0, m * n - 1)
        