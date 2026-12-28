class Solution:
    def findPaths(self, m: int, n: int, maxMove: int, startRow: int, startColumn: int) -> int:
        mod = 10**9 + 7
        paths = [[0] * n for _ in range(m)]
        paths[startRow][startColumn] = 1
        escaped = 0
        for _ in range(maxMove):
            next_paths = [[0] * n for _ in range(m)]
            for row in range(m):
                for col in range(n):
                    count = paths[row][col]
                    if not count:
                        continue
                    for r, c in ((row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1)):
                        if 0 <= r < m and 0 <= c < n:
                            next_paths[r][c] = (next_paths[r][c] + count) % mod
                        else:
                            escaped += count
            paths = next_paths
        return escaped % mod
