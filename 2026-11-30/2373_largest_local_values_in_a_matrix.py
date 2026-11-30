class Solution:
    def largestLocal(self, grid: list[list[int]]) -> list[list[int]]:
        n = len(grid)
        result = []
        for i in range(n - 2):
            row = []
            for j in range(n - 2):
                row.append(max(grid[r][c] for r in range(i, i + 3) for c in range(j, j + 3)))
            result.append(row)
        return result
