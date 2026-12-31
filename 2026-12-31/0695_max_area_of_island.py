class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        best = 0
        for i in range(rows):
            for j in range(cols):
                if not grid[i][j]:
                    continue
                grid[i][j] = 0
                stack = [(i, j)]
                area = 0
                while stack:
                    r, c = stack.pop()
                    area += 1
                    for a, b in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                        if 0 <= a < rows and 0 <= b < cols and grid[a][b]:
                            grid[a][b] = 0
                            stack.append((a, b))
                best = max(best, area)
        return best
