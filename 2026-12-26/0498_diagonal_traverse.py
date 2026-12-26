class Solution:
    def findDiagonalOrder(self, mat: list[list[int]]) -> list[int]:
        rows, cols = len(mat), len(mat[0])
        result = []
        for diagonal in range(rows + cols - 1):
            first = max(0, diagonal - cols + 1)
            last = min(rows - 1, diagonal)
            indices = range(first, last + 1) if diagonal % 2 else range(last, first - 1, -1)
            result.extend(mat[row][diagonal - row] for row in indices)
        return result
